FROM rocker/r-ver:4.6.1 AS build

ENV RENV_CONFIG_REPOS_OVERRIDE=https://cran.r-project.org \
    RENV_CONFIG_CACHE_ENABLED=false \
    RENV_CONFIG_PPM_ENABLED=false

RUN apt-get update && apt-get install -y --no-install-recommends \
    cmake curl make libuv1-dev libcurl4-openssl-dev libssl-dev \
    zlib1g-dev libicu-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /build
COPY .Rprofile renv.lock ./
COPY renv/activate.R renv/settings.json ./renv/

RUN mkdir -p /opt/forecast-library \
    && Rscript -e 'options(Ncpus = 4L); renv::restore(library = "/opt/forecast-library", prompt = FALSE)'

FROM rocker/r-ver:4.6.1

ENV R_LIBS=/opt/forecast-library

RUN apt-get update && apt-get install -y --no-install-recommends libuv1t64 \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --system --create-home --shell /usr/sbin/nologin shiny

WORKDIR /srv/shiny-server/phd-forecast
COPY --from=build /opt/forecast-library /opt/forecast-library
COPY --chown=shiny:shiny app.R ABOUT.md CHANGELOG.md ./
COPY --chown=shiny:shiny lang/ ./lang/

USER shiny
EXPOSE 3838

CMD ["Rscript", "-e", "shiny::runApp('.', host = '0.0.0.0', port = 3838)"]
