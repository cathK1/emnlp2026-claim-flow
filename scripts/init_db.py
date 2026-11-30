from pathlib import Path
import duckdb

project_dir = Path(__file__).resolve().parent.parent
schema_sql = (project_dir / "schema.sql").read_text()

db_dir = project_dir / "db"
db_dir.mkdir(exist_ok=True)

with duckdb.connect(db_dir / "aclanthology.duckdb") as db:
    db.execute(schema_sql)
    db.sql("SHOW TABLES").show()