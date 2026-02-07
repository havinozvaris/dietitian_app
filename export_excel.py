from pathlib import Path
from openpyxl import Workbook
from models import list_clients, list_bmi_records , get_diet_by_client

OUTPUT_FILE = Path(__file__).parent / "dietitian_report.xlsx"

def export_all_bmi_to_excel():
    clients = list_clients()
    if not clients:
        print("Hiç danışan yok.")
        return

    wb = Workbook()
    ws = wb.active
    ws.title = "BMI Raporu"

    ws.append(["Danışan", "Tarih", "Kilo (kg)", "BMI" , "Diyet türü"])

    for client_id , full_name, *_ in clients:
        records = list_bmi_records(client_id)

        for _, record_date , weight , bmi  in records:
            diet = get_diet_by_client(client_id, record_date)

            ws.append([
                full_name,
                record_date,
                weight,
                round(bmi, 2),
                diet if diet else "-"
            ])

    ws.column_dimensions["A"].width =22
    ws.column_dimensions["B"].width =15
    ws.column_dimensions["C"].width =12
    ws.column_dimensions["D"].width =10
    from pathlib import Path
from openpyxl import Workbook
from models import list_clients, list_bmi_records , get_diet_by_client

OUTPUT_FILE = Path(__file__).parent / "dietitian_report.xlsx"

def export_all_bmi_to_excel():
    clients = list_clients()
    if not clients:
        print("Hiç danışan yok.")
        return

    wb = Workbook()
    ws = wb.active
    ws.title = "BMI Raporu"

    ws.append(["Danışan", "Tarih", "Kilo (kg)", "BMI" , "Diyet türü"])

    for client_id , full_name, *_ in list_clients():
        records = list_bmi_records(client_id)

        for _, record_date , weight , bmi , in records:
            diet = get_diet_by_client(client_id, record_date)

            ws.append([
                full_name,
                record_date,
                weight,
                round(bmi, 2),
                diet if diet else "-"
            ])

    ws.column_dimensions["A"].width =22
    ws.column_dimensions["B"].width =20
    ws.column_dimensions["C"].width =12
    ws.column_dimensions["D"].width =10
    ws.column_dimensions["E"].width =18

    wb.save(OUTPUT_FILE)
    print(f"Excel oluşturuldu: {OUTPUT_FILE}")

if __name__ == "__main__":
    export_all_bmi_to_excel()