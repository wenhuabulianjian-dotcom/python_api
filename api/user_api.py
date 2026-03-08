from api.base_api import BaseAPI

# 继承 BaseAPI，获得强大的底层请求能力
class UserAPI(BaseAPI):
    def __init__(self, base_url):
        # 唤醒父类的初始化方法（启动 Session 发动机）
        super().__init__()
        # 接收从外部（比如 YAML）传进来的环境域名
        self.base_url = base_url

    def login(self, username, password):
        """业务操作：用户登录获取 Token"""
        url = f"{self.base_url}/auth"
        payload = {
            "username": username,
            "password": password
        }
        headers = {"Content-Type": "application/json"}
        # 直接调用父类的统一请求方法，不再直接用 requests
        return self.send_request("post", url, json=payload, headers=headers)

    def create_order(self, order_data):
        """业务操作：创建新订单"""
        url = f"{self.base_url}/booking"
        # 严格遵守 HTTP 协议，声明接收和发送的数据格式
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        return self.send_request("post", url, json=order_data, headers=headers)

    def get_booking(self, booking_id):
        """业务操作：根据订单ID查询订单详情"""
        url = f"{self.base_url}/booking/{booking_id}"
        headers = {"Accept": "application/json"}
        # 查询操作用 GET 请求，不需要传 json 载荷
        return self.send_request("get", url, headers=headers)