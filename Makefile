PY=python3
WRAPPER=organizer

.PHONY: help run dry-run apply install docker-build docker-run
enable:
	chmod +x organizer organizer.py install.sh || true
	@echo "Files made executable. Run ./organizer"

help:
	@echo "make run        # preview using python"
	@echo "make dry-run    # preview using python"
	@echo "make apply      # run organizer with --apply"
	@echo "make install    # install organizer to ~/.local/bin"
	@echo "make docker-build # build docker image"
	@echo "make docker-run VOLUME=\"$HOME/Downloads:/data\" # run in docker"

run:
	$(PY) organizer.py

dry-run:
	$(PY) organizer.py --dry-run

apply:
	$(PY) organizer.py --apply

install:
	@mkdir -p $(HOME)/.local/bin
	@cp $(WRAPPER) $(HOME)/.local/bin/$(WRAPPER)
	@chmod +x $(HOME)/.local/bin/$(WRAPPER)
	@echo "Installed $(WRAPPER) to $(HOME)/.local/bin"

docker-build:
	docker build -t file-organizer:latest .

docker-run:
	: ${VOLUME:=$(HOME)/Downloads:/data}
	docker run --rm -v "${VOLUME}" -v /etc/localtime:/etc/localtime:ro file-organizer:latest /data --dry-run
