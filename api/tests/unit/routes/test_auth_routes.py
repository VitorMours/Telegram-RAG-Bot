import os 
import pytest 
import httpx

# FIXME: Refazer esses testes 

def test_auth_login(client):
    response = client.get("/api/v1/users/me")
    assert response.status_code == 200 

def test_auth_not_have_other_methods(client):
    response_patch = client.patch("/api/v1/users/me")
    response_put = client.put("/api/v1/users/me")
    response_delete = client.delete("/api/v1/users/me")
    response_options = client.options("/api/v1/users/me")
    
    assert response_patch.status_code == 405
    assert response_put.status_code == 405
    assert response_delete.status_code == 405
    assert response_options.status_code == 405



