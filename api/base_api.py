import requests


class BaseAPI:
    def __init__(self):
        # 使用 Session() 而不是普通的 requests。
        # Session 的好处是能自动维持 Cookie，且底层会自动复用 TCP 连接，极大提升自动化执行速度。
        self.session = requests.Session()

    def send_request(self, method, url, **kwargs):
        """
        全框架统一的 HTTP 请求入口
        所有的 API 模块最终都要调用这个方法来发请求
        """
        # 1. 统一的前置日志打印（未来可以替换为更高级的 logging）
        print(f"\n========== 发起 {method.upper()} 请求 ==========")
        print(f"请求地址: {url}")

        # 将传入的动态参数（如 headers, json, params）安全地提取出来打印
        if "json" in kwargs:
            print(f"请求载荷 (JSON): {kwargs['json']}")
        if "params" in kwargs:
            print(f"请求参数 (Params): {kwargs['params']}")

        # 2. 统一发送请求并加入超时控制（防御性编程）
        try:
            response = self.session.request(method, url, timeout=10, **kwargs)
            # 统一引发 HTTP 错误报警器
            response.raise_for_status()

            # 3. 统一的后置日志打印
            print(f"响应状态码: {response.status_code}")
            return response

        except requests.exceptions.RequestException as e:
            # 如果请求崩溃，在这里统一拦截并记录死因
            print(f"❌ 请求发生严重异常: {e}")
            raise e