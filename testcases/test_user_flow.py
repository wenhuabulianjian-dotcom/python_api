import allure
import pytest
import yaml
from utils.data_faker import DataFaker


def read_order_cases():
    with open("data/test_user_data.yaml", "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
        return data["create_order_cases"]


@allure.feature("订单业务链路模块")
class TestUserFlow:

    @allure.story("正向流：动态数据驱动创建新订单")
    @pytest.mark.parametrize("case_info", read_order_cases())
    def test_create_order_flow(self, api_client, case_info):
        # 0. 动态设置 Allure 标题
        allure.dynamic.title(case_info["title"])

        # 1. 启动造数引擎，获取每次都不一样的随机姓名和价格
        random_first = DataFaker.get_random_first_name()
        random_last = DataFaker.get_random_last_name()
        random_price = DataFaker.get_random_price()

        # 2. 组装终极 Payload（一半来自 YAML 的场景设定，一半来自 Faker 的随机生成）
        order_payload = {
            "firstname": random_first,
            "lastname": random_last,
            "totalprice": random_price,
            "depositpaid": case_info["depositpaid"],
            "bookingdates": {
                "checkin": "2024-05-01",
                "checkout": "2024-05-10"
            },
            "additionalneeds": case_info["additionalneeds"]
        }

        # 3. 发起请求
        response = api_client.create_order(order_payload)

        # 4. 自动化断言
        res_data = response.json()
        assert "bookingid" in res_data
        # 严苛校验：落库的随机姓名，必须等于我们刚刚生成的随机姓名
        assert res_data["booking"]["firstname"] == random_first

        print(
            f"\n✅ [{case_info['title']}] 跑通！订单号: {res_data['bookingid']}, 客户: {random_first} {random_last}, 价格: {random_price}")
        # 5. 跨接口流转：提取上一个接口返回的订单号，传给下一个查询接口
        booking_id = res_data['bookingid']
        print(f"\n---> 开始跨接口校验，查询刚刚落库的订单号: {booking_id}")

        # 调用刚写好的查询 API
        check_res = api_client.get_booking(booking_id)
        check_data = check_res.json()

        # 6. 深层闭环断言：查出来的落库数据，必须和我们随机造出来的数据一模一样
        assert check_data["firstname"] == random_first, "落库姓名不匹配！"
        assert check_data["totalprice"] == random_price, "落库价格不匹配！"
        assert check_data["depositpaid"] == case_info["depositpaid"], "落库定金状态不匹配！"
        assert check_data["additionalneeds"] == case_info["additionalneeds"], "落库附加要求不匹配！"

        print(f"✅ 数据库落库校验完美通过！订单 {booking_id} 链路全线闭环。")