import allure

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage


@allure.title("Validar login com sucesso no OrangeHRM")
@allure.description("Efetua login com credenciais válidas e valida o carregamento do dashboard.")
def test_valid_login(page, base_url, credentials):
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)

    with allure.step("Acessar a página de login"):
        login_page.goto(base_url)

    with allure.step("Preencher usuário e senha"):
        login_page.login(
            username=credentials["username"],
            password=credentials["password"]
        )

    with allure.step("Validar carregamento do dashboard"):
        dashboard_page.validate_loaded()


@allure.title("Validar mensagem de erro ao informar senha inválida")
@allure.description("Efetua tentativa de login com senha incorreta e valida a mensagem 'Invalid credentials'.")
def test_invalid_login_wrong_password(page, base_url, credentials):
    login_page = LoginPage(page)

    with allure.step("Acessar a página de login"):
        login_page.goto(base_url)

    with allure.step("Preencher usuário válido e senha inválida"):
        login_page.login(
            username=credentials["username"],
            password="ADemin"
        )

    with allure.step("Validar exibição da mensagem de erro"):
        login_page.validate_invalid_credentials_message()