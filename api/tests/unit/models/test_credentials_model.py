import pytest 
import inspect 
import importlib 


class TestCredentialModel:
    def test_if_its_running(self) -> None:
        assert True 

    def test_if_can_import_credential_models(self) -> None:
        try:
            from src.models.credentials_model import Credentials
            assert Credentials is not None
            assert inspect.isclass(Credentials)
            assert Credentials.__tablename__ == "credentials"
        except ImportError:
            pytest.fail("Nao foi possivel importar o modelo de credentials para executar testes")


    def test_if_credentials_model_have_correct_fields(self) -> None:
        try:
            from src.models.credentials_model import Credentials 
            model_columns = Credentials.__table__.columns 
            assert set(model_columns.keys()) == {
                "id",
                "email",
                "password_hash",
                "user_id",
                "created_at",
                "updated_at",
            }

        except ImportError:
            pytest.fail("Nao foi possivel importar o modelo de credentials para executar testes")

    def test_if_credentials_model_columns_have_correct_restrictions(self) -> None:
        try:
            assert True
        except ImportError:
            pytest.fail("Nao foi possivel importar o modelo de credentials para executar testes")



class TestCredentialsModelExceptions:
    def test_if_its_running(self) -> None:
            assert True 

    def test_if_can_import_credential_models(self) -> None:
        try:
            from src.models.credentials_model import Credentials
            assert Credentials is not None
        except ImportError:
            pytest.fail("Nao foi possivel importar o modelo de credentials para executar testes")
