# Lab 8 – Jenkins z lab. 7 + klient Dockera, potrzebny do "agent { docker { ... } }"
FROM jenkins/jenkins:lts

# Klient docker (sam program CLI, bez demona) skopiowany z oficjalnego obrazu
COPY --from=docker:27-cli /usr/local/bin/docker /usr/local/bin/docker

# Jenkins działa jako root, żeby mieć dostęp do gniazda /var/run/docker.sock
# z Docker Desktop (uproszczenie na potrzeby laboratorium – nie na produkcję)
USER root
