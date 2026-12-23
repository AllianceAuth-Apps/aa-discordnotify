# This file expects an .env file to exist that defines MANAGE_PY_PATH
# For example MANAGE_PY_PATH=/home/allianceserver/venv/myauth/manage.py

-include .env
export

appname = aa-discordnotify
package = discordnotify

help:
	@echo "Makefile for $(appname)"

coverage:
	coverage run $(MANAGE_PY_PATH) test $(package) --keepdb --failfast && coverage html && coverage report -m

test:
	python $(MANAGE_PY_PATH) test $(package) --keepdb --failfast
