PYTHON = uv run --python 3.12 --with-requirements requirements.txt

setup: prepare install prepare-db

prepare: req
	cp -n .env.example .env

install:
	$(PYTHON) python -m compileall task_manager

prepare-db:
	SECRET_KEY=local-test-key $(PYTHON) python manage.py migrate

serve:
	SECRET_KEY=local-test-key DEBUG=True $(PYTHON) python manage.py runserver 0.0.0.0:8000

shell:
	SECRET_KEY=local-test-key $(PYTHON) python manage.py shell

check:
	$(PYTHON) python manage.py check

lint:
	$(PYTHON) --with flake8 flake8 .

update-locale:
	django-admin makemessages -l ru

compile-locales:
	django-admin compilemessages

test:
	SECRET_KEY=local-test-key $(PYTHON) python manage.py test

test-coverage:
	SECRET_KEY=local-test-key $(PYTHON) --with coverage coverage run --source='.' manage.py test task_manager
	$(PYTHON) --with coverage coverage html
	$(PYTHON) --with coverage coverage report

req:
	@true
