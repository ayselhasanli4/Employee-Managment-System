from validation import name_check, salary_check
from employer_report import insert_employee, select_employee, salary_d
from statistics import min_salary, max_salary

def main():
    print("--- ŞİRKƏT SİSTEMİ ---")
    print("1. Yeni işçi əlavə et")
    print("2. Bütün işçilərə bax")
    print("3. Maaş statistikası")
    print("4. Çıxış")

    secim = input("\nSeçiminizi edin (1/2/3/4): ")

    if secim == "1":
        e_id = int(input("İşçi ID: "))
        e_name = input("İşçi Adı: ")
        salary = int(input("Maaş: "))
        d_id = int(input("Departament ID: "))

        if name_check(e_name) == False:
            print("Xəta: Ad boşdur!")
        elif salary_check(salary) == False:
            print("Xəta: Maaş mənfi ola bilməz!")
        else:
            insert_employee(e_id, e_name, salary, d_id)
            print("Məlumat uğurla əlavə edildi!")

    elif secim == "2":
        print("\n--- İşçi siyahısı ---")
        print(select_employee())
        print("\n--- Maaşa görə sıralama ---")
        print(salary_d())

    elif secim == "3":
        print("\n--- STATİSTİKA ---")
        print("Minimum Maaş:", min_salary())
        print("Maksimum Maaş:", max_salary())

    elif secim == "4":
        print("Sistemdən çıxılır...")

    else:
        print("Yanlış seçim etdiniz!")

if __name__ == "__main__":
    main()