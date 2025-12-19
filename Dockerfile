# FROM php:5-apache

# RUN apt-get update && apt-get install -y \
#         libfreetype6-dev \
#         libjpeg62-turbo-dev \
#         libmcrypt-dev \
#         libpng12-dev 

# RUN docker-php-ext-install pdo pdo_mysql gd


FROM php:8.2-apache
# FROM php:8.2-fpm        # faster, but requires an additional nginx container to run

RUN apt update && apt install -y zlib1g-dev libpng-dev mycli libjpeg-dev libfreetype-dev
#RUN apt-get update && apt-get install -y mysql-client # mysql-server


# Configure GD with JPEG and FreeType support
RUN docker-php-ext-configure gd --with-freetype --with-jpeg

RUN docker-php-ext-install pdo pdo_mysql gd
