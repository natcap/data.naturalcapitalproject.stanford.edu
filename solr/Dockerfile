ARG SOLR_IMAGE_VERSION=2.10-solr9-spatial

# The upstream ckan/ckan-solr images (last built 2026-05) ship Temurin
# 17.0.18, which is affected by CVE-2026-114938 ("java4shell").  Until
# upstream rebuilds, we swap in a patched JRE from the matching Ubuntu (jammy)
# Temurin image.  Once ckan/ckan-solr ships 17.0.21.1 or later, this file can
# go away and docker-compose can go back to using the upstream image directly.
#
# Both stages are pinned to linux/amd64 because ckan/ckan-solr is only
# published for amd64.  Without the pin, building on an arm64 host (e.g. an
# Apple Silicon Mac) copies an arm64 JRE into the amd64 Solr image and java
# won't run.
FROM --platform=linux/amd64 eclipse-temurin:17.0.21.1_2-jre-jammy AS jre

FROM --platform=linux/amd64 ckan/ckan-solr:${SOLR_IMAGE_VERSION}
COPY --from=jre /opt/java/openjdk /opt/java/openjdk
ENV JAVA_VERSION=jdk-17.0.21.1+2
