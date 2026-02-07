import subprocess
from pathlib import Path

CPP_EXE = Path(__file__).parent / "CPP" / "bmi"

def bmi_cpp(weight_kg: float , height_cm: float) -> float:
    inp = f"{weight_kg} {height_cm}\n"
    result = subprocess.run(
        [str(CPP_EXE)] , 
        input=inp ,
        text=True,
        capture_output=True
    )

    if result.returncode != 0:
        raise RuntimeError(f"C++ hata verdi: {result.stderr}")
    
    return float(result.stdout.strip())

