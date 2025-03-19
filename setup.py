from setuptools import setup, find_packages

setup(
    name="migration-map",
    version="0.1",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "numpy==1.24.3",
        "pandas==2.0.3",
        "scikit-learn==1.3.0",
        "fastapi==0.104.1",
        "uvicorn==0.24.0",
        "python-dotenv==1.0.0",
        "sqlalchemy==2.0.23",
        "psycopg2-binary==2.9.9",
        "pydantic==2.5.2",
        "mlxtend==0.22.0",
        "plotly==5.18.0",
        "geopandas==0.14.1",
        "folium==0.15.1"
    ],
) 