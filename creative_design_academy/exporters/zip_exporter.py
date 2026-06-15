from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from .word_exporter import OUTPUT_DIR, export_master_index, export_module_docx


def export_full_zip(modules):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    generated = [export_module_docx(module) for module in modules]
    generated.append(export_master_index(modules))
    zip_path = OUTPUT_DIR / "Creative_Design_Academy_10_Module_Word_Package.zip"
    with ZipFile(zip_path, "w", ZIP_DEFLATED) as archive:
        for path in generated:
            archive.write(path, arcname=Path(path).name)
    return zip_path

