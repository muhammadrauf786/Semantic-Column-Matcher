"""
Day 063 - Semantic Column Matcher
src/mapper_ai.py

Queries OpenAI to match schema columns between two DataFrames.
CLI entry point.
"""

import os
import sys
import json
import click
import pandas as pd
from pathlib import Path
import openai
from dotenv import load_dotenv

from .sample_extractor import extract_dataframe_profile

load_dotenv()

def generate_column_mappings(profile1: dict, profile2: dict) -> dict:
    """Uses OpenAI to deduce column correspondences and flags uncertain matching items."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        return {"mappings": {}, "uncertain_columns": []}
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are a Data Migration Architect.\n"
        "Compare the schemas and sample data of two DataFrames.\n"
        "Map columns of DataFrame 1 to the corresponding columns of DataFrame 2.\n"
        "Return a JSON object containing exactly two keys:\n"
        "  'mappings': a dictionary of { 'df1_col_name': 'df2_col_name' }\n"
        "  'uncertain_columns': an array of strings listing any columns in df1 that were ambiguous or could map to multiple targets"
    )
    
    user_prompt = (
        f"DATAFRAME 1 PROFILE:\n{json.dumps(profile1, indent=2)}\n\n"
        f"DATAFRAME 2 PROFILE:\n{json.dumps(profile2, indent=2)}"
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.1,
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content.strip())
    except Exception as e:
        print(f"⚠️ OpenAI column mapping evaluation failed: {e}")
        return {"mappings": {}, "uncertain_columns": []}

@click.command()
@click.argument("file1", type=click.Path(exists=True))
@click.argument("file2", type=click.Path(exists=True))
@click.option("--output", "-o", type=click.Path(), default="aligned_df1.csv", help="Where to save aligned df1.")
@click.option("--apply-rename", is_flag=True, help="Rename df1 columns to match df2.")
def main(file1, file2, output, apply_rename):
    """Semantic Column Matcher - Aligns schema columns between two datasets."""
    click.echo("📂 Loading datasets...")
    df1 = pd.read_csv(file1) if Path(file1).suffix.lower() == ".csv" else pd.read_json(file1)
    df2 = pd.read_csv(file2) if Path(file2).suffix.lower() == ".csv" else pd.read_json(file2)
    
    profile1 = extract_dataframe_profile(df1)
    profile2 = extract_dataframe_profile(df2)
    
    click.echo("🧠 Querying AI to match column schemas...")
    results = generate_column_mappings(profile1, profile2)
    
    mappings = results.get("mappings", {})
    uncertain = results.get("uncertain_columns", [])
    
    click.echo("\n" + "="*50)
    click.echo("📋 RESOLVED COLUMN MAPPINGS")
    click.echo("="*50)
    for k, v in mappings.items():
        click.echo(f"  {k}  --->  {v}")
    click.echo("="*50)
    
    if uncertain:
        click.secho("\n⚠️ UNCERTAIN / AMBIGUOUS COLUMNS (Verify manually):", fg="yellow", bold=True)
        for col in uncertain:
            click.secho(f"  - {col}", fg="yellow")
            
    if apply_rename:
        click.echo(f"\n⚙️ Renaming columns of DataFrame 1...")
        df1_renamed = df1.rename(columns=mappings)
        df1_renamed.to_csv(output, index=False)
        click.secho(f"🎉 Aligned dataset saved to: {output}", fg="green", bold=True)

if __name__ == "__main__":
    main()
