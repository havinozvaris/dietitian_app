from models import add_client , list_clients , delete_client , get_client_by_id , update_client , add_bmi_record , list_bmi_records, add_diet_plan, get_active_diet, list_diet_plans
from db import init_db 
from cpp_bmi import bmi_cpp
from export_excel import export_all_bmi_to_excel

def handle_bmi():
    id_input = input("BMİ hesaplanacak danışan ID: ").strip()
    try:
        client_id = int(id_input)
    except ValueError:
        print("ID saıysal olmalı!")
        return
    client = get_client_by_id(client_id)
    if not client:
        print("Bu ID yok!")
        return
    _, name , _, _, height_cm = client

    if height_cm is None:
        print("Bu danışanın boy bilgisi bulunmamaktadır , güncelle kısmından boy giriniz.")
        return
    weight_input = input("kilo (kg): ").strip()
    try:
        weight_kg = float(weight_input)
    except ValueError:
        print("Kilo sayısal olmalı!")
        return
    try:
        height_val = float(height_cm)
    except(TypeError ,ValueError):
        print("Bu danışanın boy bilgisi geçersiz (sayı değil). Güncellemeden düzeltiniz.")
        return
    try:
        bmi = bmi_cpp(weight_kg , float(height_cm))
    except Exception as e :
        print("BMİ hesaplanamadı:", e)
        return
    category = bmi_category(bmi)
    print(f"{name} için BMİ:{bmi:.2f}")
    print(f"Durum:{category}")

    save = input("Kaydedilsin mi ? (E/H): ").strip().lower()
    if save == "e":
        add_bmi_record(client_id , weight_kg , bmi)
        print("BMİ kaydı eklendi.")
    
def bmi_category(bmi):
    if bmi < 18.5:
        return "zayıf" 
    elif bmi < 25:
        return "normal"
    elif bmi < 30 :
        return "fazla kilolu"
    else:
        return "obez"
    
    

def main():
    init_db()
    print("DB hazır")
    while True:
        print("1-Danışan ekle")
        print("2-Danışan listele")
        print("3-Danışan sil")
        print("4-Danışan güncelle")
        print("5-BMİ hesapla")
        print("6-BMİ geçmişi listele")
        print("7-BMİ geçmişini excel'e aktar")
        print("8-Diyet planı ekle")
        print("9-Diyet geçmişi listele")
        print("10-Çıkış yap")
        prompt = "\nYapmak istediğiniz işlemi seçiniz:\n"
        while True:
            secim = input(prompt).strip()
            prompt = ""
            if not secim:
               continue
            if secim.startswith("source "):
              continue
            if secim.startswith("python"):
               continue
            break
        if secim == "10":
            print("çıkış yapılıyor...")
            break
        elif secim == "1":
            full_name = input("Ad soyad:").strip()
            phone = input("Telefon:").strip()
            birth_year = input("Doğum yılı:").strip()
            height_cm = input("Boy:").strip()
            try:
                phone = phone or None
                birth_year = int(birth_year) if birth_year else None
                height_cm = float(height_cm) if height_cm else None
            except ValueError:
                print("\nHatalı giriş! doğum yılı ve boy sayısal olmalı.")
                print("örnek: Doğum yılı = 1999 , boy = 165 veya 165.5\n")
                continue
            add_client(full_name=full_name ,
                        phone=phone , 
                        birth_year=birth_year ,
                        height=height_cm)
            print("Danışan eklendi!")
            
        elif secim == "2":
            rows = list_clients()
            if not rows : 
                print("Henüz danışan eklenmedi!")
            else:
                print("\n---Danışanlar---\n")
                for i ,r in enumerate(rows , start = 1):
                        id_ ,name , phone , birth_year , height_cm , created_at = r
                        print(f"{i} {name} | Telefon: {phone} | doğum tarihi: {birth_year} | Boy: {height_cm} | ID: {id_}")

        elif secim == "3":
            client_id = input("silmek istediğiniz danışan ID: ").strip()
            try:
                client_id = int(client_id)
            except ValueError:
                print("ID sayısal olmalı!")
                continue 
            deleted = delete_client(client_id)

            if deleted == 1:
                print("Danışan silindi")
            else:
                print("Bu ID bulunamadı!")
        elif secim == "4":
            id_input = input("Güncellenecek danışan ID: ").strip()
            try:
                client_id = int(id_input)
            except ValueError:
                print("Kullanıcı bulunamadı!")
                continue
            client = get_client_by_id(client_id)
            if not client:
                print("Bu ID yok!")
                continue
            _, old_name , old_phone , old_birth , old_height = client

            new_name = input(f"Ad Soyad ({old_name}): ").strip()
            new_phone = input(f"Telefon ({old_phone}): ").strip()
            new_birth = input(f"Doğum yılı ({old_birth}): ").strip()
            new_height = input(f"Boy ({old_height}): ").strip()

            new_name = new_name if new_name else old_name
            new_phone = new_phone if new_phone else old_phone

            try:
                new_birth = int(new_birth) if new_birth else old_birth
                new_height = float(new_height) if new_height else old_height
            except ValueError:
                print("Doğum yılı ve boy sayısal olmalı!")
                continue
           
            updated = update_client(
               client_id , 
               new_name , 
               new_phone,
               new_birth,
               new_height
           )
            if updated == 1 :
                print("Danışan güncellendi!")
            else:
                print("Güncelleme başarısız!")
        elif secim == "5":
            handle_bmi()

        elif secim == "6":
            id_input = input("BMI geçmişi görüntülenecek danışan ID: ").strip()
            try:
                client_id = int(id_input)
            except ValueError:
                print("ID sayısal olmalı!")
                continue
            records = list_bmi_records(client_id)
            if not records:
                print("Bu danışan için BMI kaydı yok.")
            else:
                print("\n---BMİ GEÇMİŞİ---\n")
                for rec_id , rec_date , w , b in records:
                    print(f"{rec_date} | Kilo: {w} kg | BMI: {b:.2f} | kayıt ID: {rec_id}")
        elif secim == "7":
                export_all_bmi_to_excel()
                print("Excel raporu oluşturuldu: dietitian_report.xlsx")
                try:
                    export_all_bmi_to_excel()
                except ValueError:
                    print("ID sayısal olmalı!")
        elif secim == "8":
            id_input= input("Diyet eklenecek danışan ID: ").strip()
            try:
                client_id = int(id_input)
            except ValueError:
                print("ID sayısal olmalı!")
                continue
            diet_type = input("Diyet türü : ")
            if not diet_type:
                print("Diyet türü boş olamaz!")
                continue
            add_diet_plan(client_id , diet_type)
            print("Diyet planı eklendi.")
            
        elif secim == "9":
            id_input = input("Diyet geçmişi görüntülenecek danışan ID: ").strip()
            try:
                client_id = int(id_input)
            except ValueError:
                print("ID sayısal olmalı!")
                continue
            active = get_active_diet(client_id)
            if active:
                diet_type , start_date = active
                print(f"~Aktif diyet: {diet_type} (Başlangıç: {start_date})")
            else:
                print("Aktif diyet yok.")
            plans = list_diet_plans(client_id)
            if not plans:
                print("Diyet geçmişi yok.")
                continue
            print("\n----Diyet Geçmişi----\n")
            for diet_type , start_date , end_date in plans:
                end_txt = end_date if end_date else "AKTİF"
                print(f"- {diet_type} | {start_date} -> {end_txt}")
        else:
            print("Geçersiz seçim ! Lütfen 1-10 arası bir değer giriniz.")
       

if __name__ == "__main__":
    main()