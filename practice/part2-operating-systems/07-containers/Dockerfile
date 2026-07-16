FROM python:3.12-slim

RUN useradd --create-home --uid 10001 learner
WORKDIR /app
COPY --chown=learner:learner hello_app.py /app/hello_app.py
USER learner
ENV APP_MODE=container
CMD ["python", "/app/hello_app.py"]
