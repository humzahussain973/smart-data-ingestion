# Use a slim Python image
FROM python:3.10-slim

# Set the working directory
WORKDIR /usr/app/dbt

# Install dbt-postgres and other useful tools
RUN pip install dbt-postgres

# Copy the dbt project code into the container
COPY . .

# The command is overridden in docker-compose.yml to 'sleep infinity'
# This keeps the container running so we can exec into it and run dbt commands.
# CMD ["dbt", "run"]