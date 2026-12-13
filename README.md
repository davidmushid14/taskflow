# TaskFlow

Gestionnaire de tâches en ligne de commande, écrit en Python.

## Installation

bash
git clone git@github.com:davidmushid14/taskflow.git
cd taskflow
python -m venv .venv
source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements.txt

## Utilisation

python taskflow.py add "Acheter du pain"
python taskflow.py list
python taskflow.py done 1

## Tests

pytest
Auteur

David Numbi — @davidmushid14