import pytest
import time
class TestLimits:
    @pytest.fixture(autouse=True, scope='session')
    def footer_session_scope(self):
        """Сообщает время в конце session(сеанса)."""
        yield
        now = time.time()
        print('--')
        print('finished : {}'.format(time.strftime('%d %b %X', time.localtime(now))))
        print('-----------------')

    @pytest.fixture(scope="session", autouse=True)
    def setup_once(self):
        # Регистрация ФП
        self.register_fp()
        # Регистрация ЮЛ
        self.register_ul()
        # Установка общесистемного лимита 300 для ЮЛ
        self.set_system_limit_ul(300)
        yield
        # Здесь можно добавить финализацию на уровне сессии, если нужно

    @pytest.fixture(scope="function", autouse=False)
    def register_private_limit_type7(self):
        # Установка индивидуального лимита 500 с типом 7
        self.set_individual_limit_ul(500, limit_type=7)
        yield
        # Удаление индивидуального лимита после каждого теста
        self.delete_individual_limit_ul(500, limit_type=7)

    def register_fp(self):
        print("Регистрируем ФП")

    def register_ul(self):
        print("Регистрируем ЮЛ")

    def set_system_limit_ul(self, value):
        print(f"Устанавливаем общесистемный лимит ЮЛ = {value}")

    def set_individual_limit_ul(self, value, limit_type):
        print(f"Устанавливаем индивидуальный лимит ЮЛ = {value} с типом {limit_type}")

    def delete_individual_limit_ul(self, value, limit_type):
        print(f"Удаляем индивидуальный лимит ЮЛ = {value} с типом {limit_type}")

    def transfer_from_emitter_to_fp(self, amount):
        print(f"Перевод от Эмитента на счет ФП: {amount}")

    def transfer_from_fp_to_ul(self, amount):
        print(f"Перевод от ФП на ЮЛ (Fi2B): {amount}")

    def test_transfers(self, register_private_limit_type7):
        self.transfer_from_emitter_to_fp(500)
        self.transfer_from_fp_to_ul(500)
        # Тут можно добавить ассерты для проверки успешности операций
