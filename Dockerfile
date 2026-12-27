FROM ubuntu:24.04
# The versions of the packages are not pinned: the Ubuntu repositories only keep the latest security updates
# hadolint ignore=DL3008
RUN apt-get update \
    && apt-get install -y --no-install-recommends python3 cron mailutils \
    && rm -rf /var/lib/apt/lists/*
COPY . /opt/reviewer-stats
RUN chmod 777 /opt/reviewer-stats
HEALTHCHECK CMD ["pidof", "cron"]
# cron has to run as root to run the jobs of the users: the container keeps the root user
# trivy:ignore:DS-0002
# checkov:skip=CKV_DOCKER_3: cron must run as root
CMD ["cron", "-f"]
