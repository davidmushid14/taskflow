"""Tests pour TaskFlow."""
import json
import os
from pathlib import Path

import pytest

import taskflow


@pytest.fixture(autouse=True)
def clean_data(tmp_path, monkeypatch):
    """Utilise un fichier tasks.json temporaire pour chaque test."""
    monkeypatch.chdir(tmp_path)
    yield


def test_add_task():
    taskflow.add_task("Acheter du pain")
    tasks = taskflow.load_tasks()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Acheter du pain"
    assert tasks[0]["done"] is False


def test_complete_task():
    taskflow.add_task("Faire les devoirs")
    taskflow.complete_task(1)
    tasks = taskflow.load_tasks()
    assert tasks[0]["done"] is True


def test_list_tasks_empty(capsys):
    taskflow.list_tasks()
    captured = capsys.readouterr()
    assert "Aucune tâche" in captured.out

def test_delete_task():
    taskflow.add_task("À supprimer")
    taskflow.delete_task(1)
    assert taskflow.load_tasks() == []
