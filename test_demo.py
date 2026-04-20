import pytest
import allure


@allure.feature("登录功能")
@allure.story("正确用户名密码登录")
def test_login_success():
    username = "admin"
    password = "123456"

    with allure.step("输入用户名和密码"):
        assert username == "admin"

    with allure.step("点击登录"):
        result = "success"

    with allure.step("验证登录结果"):
        assert result == "success"


@allure.feature("登录功能")
@allure.story("错误密码登录")
def test_login_fail():
    username = "admin"
    password = "wrong"

    with allure.step("输入用户名和错误密码"):
        assert password == "wrong"

    with allure.step("点击登录"):
        result = "fail"

    with allure.step("验证登录失败"):
        assert result == "fail"
