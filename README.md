# Weather CLI -- Quick Overview

A simple command‑line tool that fetches current weather data for any
city.

## Features

-   Retrieves live weather data from API.
-   Caches results to reduce API calls.
-   CLI flags: `--city`, `--verbose`, `--help`.
-   Automatically handles cache expiration.

## Usage

``` bash
python -m weather.cli --city Baku
python -m weather.cli --city London --verbose


## Project Structure

    src/
      weather/
        cli.py
        api.py
        cache.py

## Installation

``` bash
pip install -e .
```
