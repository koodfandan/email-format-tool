import json
from pathlib import Path

TEMPLATES_FILE = Path(__file__).parent / "templates.json"

DEFAULT_TEMPLATES = [
    # ===== 基础格式 =====
    {"name": "[基础] 邮箱:密码", "template": "{email}:{password}", "category": "基础格式"},
    {"name": "[基础] 邮箱----密码", "template": "{email}----{password}", "category": "基础格式"},
    {"name": "[基础] 邮箱|密码", "template": "{email}|{password}", "category": "基础格式"},
    {"name": "[基础] 邮箱;密码", "template": "{email};{password}", "category": "基础格式"},
    {"name": "[基础] 邮箱 密码", "template": "{email} {password}", "category": "基础格式"},
    {"name": "[基础] 邮箱\t密码(TAB)", "template": "{email}\t{password}", "category": "基础格式"},

    # ===== 恢复信息 =====
    {"name": "[恢复] 邮箱:密码:恢复邮箱", "template": "{email}:{password}:{recovery}", "category": "恢复信息"},
    {"name": "[恢复] 邮箱----密码----恢复邮箱", "template": "{email}----{password}----{recovery}", "category": "恢复信息"},
    {"name": "[恢复] 邮箱|密码|恢复邮箱", "template": "{email}|{password}|{recovery}", "category": "恢复信息"},
    {"name": "[恢复] 邮箱:密码:手机号", "template": "{email}:{password}:{phone}", "category": "恢复信息"},
    {"name": "[恢复] 邮箱:密码:恢复邮箱:手机号", "template": "{email}:{password}:{recovery}:{phone}", "category": "恢复信息"},
    {"name": "[恢复] 邮箱----密码----恢复邮箱----手机号", "template": "{email}----{password}----{recovery}----{phone}", "category": "恢复信息"},

    # ===== Graph API (Microsoft) =====
    {"name": "[Graph] 邮箱:密码:ClientID:RefreshToken", "template": "{email}:{password}:{client_id}:{refresh_token}", "category": "Graph API"},
    {"name": "[Graph] 邮箱:密码:AccessToken", "template": "{email}:{password}:{access_token}", "category": "Graph API"},
    {"name": "[Graph] 邮箱:密码:RefreshToken", "template": "{email}:{password}:{refresh_token}", "category": "Graph API"},
    {"name": "[Graph] 邮箱:ClientID:RefreshToken", "template": "{email}:{client_id}:{refresh_token}", "category": "Graph API"},
    {"name": "[Graph] 邮箱:密码:ClientID:ClientSecret:RefreshToken", "template": "{email}:{password}:{client_id}:{client_secret}:{refresh_token}", "category": "Graph API"},
    {"name": "[Graph] 邮箱|密码|ClientID|RefreshToken", "template": "{email}|{password}|{client_id}|{refresh_token}", "category": "Graph API"},
    {"name": "[Graph] 邮箱----密码----ClientID----RefreshToken", "template": "{email}----{password}----{client_id}----{refresh_token}", "category": "Graph API"},

    # ===== IMAP =====
    {"name": "[IMAP] 邮箱:密码:IMAP服务器", "template": "{email}:{password}:{imap_host}", "category": "IMAP"},
    {"name": "[IMAP] 邮箱:密码:IMAP服务器:端口", "template": "{email}:{password}:{imap_host}:{imap_port}", "category": "IMAP"},
    {"name": "[IMAP] 邮箱|密码|IMAP服务器|端口", "template": "{email}|{password}|{imap_host}|{imap_port}", "category": "IMAP"},

    # ===== POP3 =====
    {"name": "[POP3] 邮箱:密码:POP3服务器:端口", "template": "{email}:{password}:{pop3_host}:{pop3_port}", "category": "POP3"},
    {"name": "[POP3] 邮箱|密码|POP3服务器|端口", "template": "{email}|{password}|{pop3_host}|{pop3_port}", "category": "POP3"},

    # ===== SMTP =====
    {"name": "[SMTP] 邮箱:密码:SMTP服务器:端口", "template": "{email}:{password}:{smtp_host}:{smtp_port}", "category": "SMTP"},
    {"name": "[SMTP] 邮箱|密码|SMTP服务器|端口", "template": "{email}|{password}|{smtp_host}|{smtp_port}", "category": "SMTP"},

    # ===== Mail Access (IMAP+SMTP) =====
    {"name": "[MailAccess] 邮箱:密码:IMAP:端口:SMTP:端口", "template": "{email}:{password}:{imap_host}:{imap_port}:{smtp_host}:{smtp_port}", "category": "MailAccess"},
    {"name": "[MailAccess] 邮箱|密码|IMAP|端口|SMTP|端口", "template": "{email}|{password}|{imap_host}|{imap_port}|{smtp_host}|{smtp_port}", "category": "MailAccess"},

    # ===== Token / Cookie =====
    {"name": "[Token] 邮箱:密码:Token", "template": "{email}:{password}:{token}", "category": "Token/Cookie"},
    {"name": "[Token] 邮箱:密码:AppPassword", "template": "{email}:{password}:{app_password}", "category": "Token/Cookie"},
    {"name": "[Token] 邮箱:密码:2FA密钥", "template": "{email}:{password}:{2fa_secret}", "category": "Token/Cookie"},
    {"name": "[Token] 邮箱:密码:Cookie", "template": "{email}:{password}:{cookie}", "category": "Token/Cookie"},
    {"name": "[Token] 邮箱:密码:Token:Cookie", "template": "{email}:{password}:{token}:{cookie}", "category": "Token/Cookie"},
    {"name": "[Token] 邮箱|密码|Token", "template": "{email}|{password}|{token}", "category": "Token/Cookie"},

    # ===== Proxy =====
    {"name": "[Proxy] 邮箱:密码:代理", "template": "{email}:{password}:{proxy}", "category": "Proxy"},
    {"name": "[Proxy] 邮箱:密码:代理IP:代理端口", "template": "{email}:{password}:{proxy_host}:{proxy_port}", "category": "Proxy"},
    {"name": "[Proxy] 邮箱:密码:代理IP:端口:代理账号:代理密码", "template": "{email}:{password}:{proxy_host}:{proxy_port}:{proxy_user}:{proxy_pass}", "category": "Proxy"},
    {"name": "[Proxy] 邮箱|密码|代理IP|端口", "template": "{email}|{password}|{proxy_host}|{proxy_port}", "category": "Proxy"},

    # ===== 个人信息 =====
    {"name": "[个人] 邮箱:密码:姓:名", "template": "{email}:{password}:{first_name}:{last_name}", "category": "个人信息"},
    {"name": "[个人] 邮箱:密码:姓:名:生日", "template": "{email}:{password}:{first_name}:{last_name}:{birthday}", "category": "个人信息"},
    {"name": "[个人] 邮箱:密码:姓:名:生日:国家", "template": "{email}:{password}:{first_name}:{last_name}:{birthday}:{country}", "category": "个人信息"},
    {"name": "[个人] 邮箱|密码|姓|名|生日", "template": "{email}|{password}|{first_name}|{last_name}|{birthday}", "category": "个人信息"},

    # ===== 综合格式 =====
    {"name": "[综合] 邮箱:密码:恢复邮箱:Token", "template": "{email}:{password}:{recovery}:{token}", "category": "综合"},
    {"name": "[综合] 邮箱:密码:IMAP:端口:Token", "template": "{email}:{password}:{imap_host}:{imap_port}:{token}", "category": "综合"},
    {"name": "[综合] 邮箱:密码:AppPassword:IMAP:端口:SMTP:端口", "template": "{email}:{password}:{app_password}:{imap_host}:{imap_port}:{smtp_host}:{smtp_port}", "category": "综合"},
    {"name": "[综合] 邮箱:密码:UserAgent", "template": "{email}:{password}:{user_agent}", "category": "综合"},
    {"name": "[综合] 邮箱:密码:Cookie:UserAgent", "template": "{email}:{password}:{cookie}:{user_agent}", "category": "综合"},
]

# 所有分类列表
CATEGORIES = ["全部", "基础格式", "恢复信息", "Graph API", "IMAP", "POP3", "SMTP", "MailAccess", "Token/Cookie", "Proxy", "个人信息", "综合"]


def load_templates() -> list[dict]:
    if TEMPLATES_FILE.exists():
        with open(TEMPLATES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return DEFAULT_TEMPLATES.copy()


def save_templates(templates: list[dict]):
    with open(TEMPLATES_FILE, "w", encoding="utf-8") as f:
        json.dump(templates, f, ensure_ascii=False, indent=2)


def add_template(name: str, template: str) -> list[dict]:
    templates = load_templates()
    templates.append({"name": name, "template": template})
    save_templates(templates)
    return templates


def delete_template(index: int) -> list[dict]:
    templates = load_templates()
    if 0 <= index < len(templates):
        templates.pop(index)
        save_templates(templates)
    return templates
