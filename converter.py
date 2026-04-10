import re


def parse_template(template: str) -> list[str]:
    """从模板中提取字段名列表，如 '{email}----{password}' -> ['email', 'password']"""
    return re.findall(r'\{(\w+)\}', template)


def template_to_regex(template: str) -> re.Pattern:
    """将模板转换为正则表达式，用于匹配输入行。
    
    '{email}----{password}' -> r'(?P<email>.+?)----(?P<password>.+)'
    最后一个字段用贪婪匹配(.+)，其余用非贪婪(.+?)
    """
    fields = parse_template(template)
    if not fields:
        raise ValueError("模板中未找到任何字段（使用 {字段名} 格式）")

    # 转义模板中的特殊正则字符（除了花括号占位符）
    # 先把 {field} 替换为临时标记
    temp = template
    placeholders = {}
    for i, field in enumerate(fields):
        marker = f"__FIELD_{i}__"
        temp = temp.replace(f"{{{field}}}", marker, 1)
        placeholders[marker] = field

    # 转义正则特殊字符
    temp = re.escape(temp)

    # 替换回命名捕获组
    markers = list(placeholders.keys())
    for i, marker in enumerate(markers):
        escaped_marker = re.escape(marker)
        field = placeholders[marker]
        if i == len(markers) - 1:
            # 最后一个字段用贪婪匹配
            temp = temp.replace(escaped_marker, f'(?P<{field}>.+)')
        else:
            temp = temp.replace(escaped_marker, f'(?P<{field}>.+?)')

    return re.compile(f'^{temp}$')


def convert_line(line: str, input_regex: re.Pattern, output_template: str) -> str | None:
    """将一行数据从输入格式转换为输出格式。
    
    返回转换后的字符串，如果匹配失败返回 None。
    """
    match = input_regex.match(line.strip())
    if not match:
        return None

    result = output_template
    for field, value in match.groupdict().items():
        result = result.replace(f'{{{field}}}', value)
    return result


def convert_batch(
    data: str,
    input_template: str,
    output_template: str,
    remove_empty: bool = True,
    remove_duplicates: bool = False,
) -> tuple[str, int, int]:
    """批量转换数据。
    
    返回: (转换结果, 成功行数, 失败行数)
    """
    input_regex = template_to_regex(input_template)
    output_fields = parse_template(output_template)
    input_fields = parse_template(input_template)

    # 检查输出模板的字段是否都在输入模板中
    missing = set(output_fields) - set(input_fields)
    if missing:
        raise ValueError(f"输出模板包含输入模板中不存在的字段: {', '.join(missing)}")

    lines = data.splitlines()
    results = []
    success = 0
    failed = 0

    seen = set()
    for line in lines:
        stripped = line.strip()
        if remove_empty and not stripped:
            continue

        converted = convert_line(stripped, input_regex, output_template)
        if converted is not None:
            if remove_duplicates:
                if converted in seen:
                    continue
                seen.add(converted)
            results.append(converted)
            success += 1
        else:
            failed += 1

    return '\n'.join(results), success, failed
