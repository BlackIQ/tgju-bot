COMPOSE_APP = docker compose -p tgju-bot

.PHONY: pull up down build restart logs ps network

network:
	docker network inspect tgju-network >/dev/null 2>&1 || docker network create tgju-network

pull:
	git pull

up: network
	$(COMPOSE_APP) up -d

down:
	$(COMPOSE_APP) down

build:
	$(COMPOSE_APP) build

logs:
	$(COMPOSE_APP) logs -f

ps:
	$(COMPOSE_APP) ps

restart: down pull build up
