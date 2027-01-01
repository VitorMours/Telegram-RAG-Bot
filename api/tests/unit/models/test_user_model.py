import inspect 
import importlib 
import pytest
from sqlalchemy.exc import IntegrityError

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

    def test_if_can_get_the_full_name_by_property(self) -> None: 
        try:
            from src.models.users_model import User 
            user = User(first_name="Jose", last_name="Maria")
            assert user.full_name == "Jose Maria"
        except ImportError: 
            pytest.fail("Nao foi possivel fazer a importacao do modelo do usuario para testes")

    def test_if_get_full_name_with_only_first_name_return_first_name(self) -> None: 
        try:
            from src.models.users_model import User 
            user = User(first_name="Pietro")
            assert user.full_name == "Pietro"
        except ImportError:
            pytest.fail("Nao foi possivel fazer a importacao do modelo do usuario para testes")

    def test_if_model_have_correct_columns(self) -> None:
        try:
            from src.models.users_model import User 

            model_columns = User.__table__.columns 
            assert set(model_columns.keys()) == {
                "id",
                "first_name",
                "last_name",
                "created_at",
                "updated_at",
            }
        except ImportError:
            pytest.fail("Nao foi possivel fazer a importacao do modelo do usuario para testes")

    def test_if_model_columns_have_correct_configurations(self) -> None: 
        try:
            from src.models.users_model import User 
            model_columns = User.__table__.columns 

            assert model_columns["first_name"].nullable is False
            assert model_columns["created_at"].nullable is False
            assert model_columns["updated_at"].nullable is False

            assert model_columns["last_name"].nullable is True

            assert model_columns["id"].primary_key is True


        except ImportError:
            pytest.fail("Nao foi possivel fazer a importacao do modelo do usuario para testes")

class TestUserModelExceptions:
    def test_if_its_running(self) -> None:
        assert True 

    def test_if_creating_user_witthout_name_raises_error(self, db_session) -> None:
        try:
            from src.models.users_model import User 
            with pytest.raises(IntegrityError):
                user = User(last_name="Pietro")
                db_session.add(user)
                db_session.commit()
        except ImportError:
            pytest.fail("Nao foi possivel fazer a importacao do modelo de usuario para testes de excecoes")

    def test_if_create_user_without_first_and_last_name_raises_error(self, db_session) -> None:
        try:
            from src.models.users_model import User 
            with pytest.raises(IntegrityError):
                user = User() 
                db_session.add(user)
                db_session.commit()
        except ImportError:
            pytest.fail("Nao foi possivel fazer a importacao do modelo de usuario para testes de excecoes")