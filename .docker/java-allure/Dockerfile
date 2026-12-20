FROM alpine:3.24
ARG ALLURE_VERSION=2.46.2

RUN apk --no-cache add openjdk25-jre-headless unzip

RUN wget https://repo.maven.apache.org/maven2/io/qameta/allure/allure-commandline/$ALLURE_VERSION/allure-commandline-${ALLURE_VERSION}.zip \
    && unzip allure-commandline-${ALLURE_VERSION}.zip \
    && rm -fv allure-commandline-${ALLURE_VERSION}.zip

ENV PATH=/allure-${ALLURE_VERSION}/bin:$PATH
