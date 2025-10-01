# use venv 
Invoke-Expression (poetry env activate)
or : eval $(poetry env activate)
poetry env info
# install dependences 
poetry install
# execute program
poetry run python .\src\test_python_proj\pipeline_main.py