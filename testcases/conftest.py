import pytest
import yaml
from api.user_api import UserAPI

@pytest.fixture(scope="session")
def env_config():
    """读取全局环境配置"""
    with open("config/env_sit.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

@pytest.fixture(scope="session")
def api_client(env_config):
    """初始化全局 API 客户端，并完成全局登录"""
    base_url = env_config["base_url"]
    username = env_config["admin_user"]
    password = env_config["admin_pass"]

    # 1. 实例化业务 API
    client = UserAPI(base_url)

    # 2. 调用业务 API 的登录方法
    login_res = client.login(username, password)
    token = login_res.json()["token"]
    print(f"\n[全局前置] 登录成功，获取全局 Token: {token}")

    # 3. 核心魔法：把 Token 强行塞进底层 Session 的 Headers 里
    # 这样后续无论调用 client 的什么方法，都会自动带上这个通行证，不用再手动传了！
    client.session.headers.update({"Cookie": f"token={token}"})

    # 把配置好的、处于已登录状态的客户端返回给用例
    return client