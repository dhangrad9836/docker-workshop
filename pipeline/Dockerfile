FROM python:3.13.11-slim

#copy uv from the binary file to the bin file
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/

#current directory
WORKDIR /code

# Add virtual environment to PATH so we can use installed packages
ENV PATH="/code/.venv/bin:$PATH"


#copy the pyproject.toml .python-version uv.lock which uv created to the current directory
COPY pyproject.toml .python-version uv.lock ./

#runs the dependencies inside the uv.lock file
RUN uv sync --locked


# RUN pip install pandas pyarrow



#copy pipeline from the host system to the "." docker image
COPY ingest_data.py .

ENTRYPOINT ["python", "ingest_data.py"]


# docker run -it --rm \
#   --network=pg-network \
#   taxi_ingest:v001 \
#   --pg-user=root \
#   --pg-password=root \
#   --pg-host=pgdatabase \
#   --pg-port=5432 \
#   --pg-db=ny_taxi \
#   --chunk_size=100000 \
#   --target-table=yellow_taxi_trips_2021_1


# docker run -it --rm \
#   --network=pg-network \
#   taxi_ingest:v002 \
#   --pg-user=root \
#   --pg-pass=root \
#   --pg-host=localhost \
#   --pg-port=5432 \
#   --pg-db=ny_taxi \
#   --year=2021 \
#   --month=1 \
#   --target-table=yellow_taxi_trips_2021_1 \