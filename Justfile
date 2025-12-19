set shell := ["bash", "-c"]

# set dotenv-load

# show list of commands
help:
    just --list

# install python dependencies
setup:
    pip install -r requirements.txt

# clean up dev dependencies
clean:
    rm -rf __pycache__

# kill the local dev process by port in case it's running detached
kill:
    lsof -i tcp:8000 -t | xargs kill

# # run linting and auto-fixing
# lint:
#     ruff format
#     ruff check --fix --unsafe-fixes

# run tests
test *args:
    python manage.py test {{ args }}

# start the demo static file server image host
start-demo-static-server:
    cd demo_static_files && docker-compose up
    
# start the development server with the production database
dev-with-production:
    PHOTO_SERVER_BASE_URL=https://winnarainbowpictures.foodnotblogs.com DATABASE_PATH=db/prod.sqlite python manage.py runserver

# start the development server with the demo database
dev:
    python manage.py runserver
