import inspect 
import importlib 
import pytest

class TestUserModel:
    def test_if_can_import(self) -> None:
        try:
            from src.models.users_model import User 
            assert inspect.isclass(User)
            assert User is not None

        except ImportError:
            pytest.fail("Nao foi possivel fazer a importacao do modelo do usuario para testes")


    def test_if_can_create_user_without_surname(self, db_session) -> None:
        try:
            from src.models.users_model import User 
            user = User(
                first_name="Vitor",
            )
            db_session.add(user)
            db_session.commit()
            db_session.refresh(user)
            assert user.first_name == "Vitor"
            assert user.last_name is None
        except ImportError:
            pytest.fail("Nao foi possivel fazer a importacao do modelo do usuario para testes")

    def test_if_can_create_user_with_surname(self, db_session) -> None:
        try:
            from src.models.users_model import User 
            user = User(
                first_name="Vitor",
                last_name="Silva"
            )
            db_session.add(user)
            db_session.commit()
            db_session.refresh(user)
            assert user.first_name == "Vitor"
            assert user.last_name == "Silva"
        except ImportError:
            pytest.fail("Nao foi possivel fazer a importacao do modelo do usuario para testes")



class TestUserModelExceptions:
    pass