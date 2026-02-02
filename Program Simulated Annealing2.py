import pandas as pd
import numpy as np


np.random.seed(10)

jam_belajar = np.linspace(1, 10, 50)
nilai_dasar = 5 * jam_belajar + 50
noise = np.random.normal(0, 3, 50)
nilai_ujian = np.clip(nilai_dasar + noise, 40, 100).round(0).astype(int)

df = pd.DataFrame({
    "No": range(1, 51),
    "Nama": [f"Mhs{i}" for i in range(1, 51)],
    "Jam_Belajar": jam_belajar.round(2),
    "Nilai_Ujian": nilai_ujian
})


a = 5.0              
T = 10.0            
alpha = 0.8          
max_iter = 5         


a_baru_list = [5.6, 5.9, 5.4, 6.0, 5.7]


with pd.ExcelWriter("Hasil_SA_50Mahasiswa_StepByStep.xlsx", engine="openpyxl") as writer:


    df.to_excel(writer, sheet_name="Tahap1_Data", index=False)

    for iteration in range(max_iter):
        print(f"\n================== Iterasi {iteration+1} ==================")

        df_iter = df.copy()
        df_iter["a_lama"] = a
        df_iter["a_baru"] = a_baru_list[iteration]


        y_hat = np.clip(a * df_iter["Jam_Belajar"], 0, 100)
        error = df_iter["Nilai_Ujian"] - y_hat
        mse_lama = (error ** 2).mean()

        print(f"MSE Lama = {mse_lama:.4f}")

        a_baru = a_baru_list[iteration]
        y_hat_baru = np.clip(a_baru * df_iter["Jam_Belajar"], 0, 100)
        error_baru = df_iter["Nilai_Ujian"] - y_hat_baru
        mse_baru = (error_baru ** 2).mean()

        print(f"MSE Baru = {mse_baru:.4f}")

    
        delta_E = mse_baru - mse_lama

        if delta_E < 0:
            keputusan = "DITERIMA"
            a = a_baru
        else:
            keputusan = "DITOLAK"

        print(f"Delta_E = {delta_E:.4f}")
        print(f"Keputusan = {keputusan}")

        T = alpha * T

        df_iter["y_hat"] = y_hat.round(2)
        df_iter["Error"] = error.round(2)
        df_iter["Error^2"] = (error ** 2).round(2)
        df_iter["y_hat_baru"] = y_hat_baru.round(2)
        df_iter["Error_baru"] = error_baru.round(2)
        df_iter["Error_baru^2"] = (error_baru ** 2).round(2)
        df_iter["MSE_lama"] = round(mse_lama, 4)
        df_iter["MSE_baru"] = round(mse_baru, 4)
        df_iter["Delta_E"] = round(delta_E, 4)
        df_iter["Keputusan"] = keputusan

        sheet_name = f"Iterasi{iteration+1}"
        df_iter.to_excel(writer, sheet_name=sheet_name, index=False)


print("\n===================================")
print("Parameter akhir a =", a)
print("Semua iterasi berhasil disimpan ke:")
print("Hasil_SA_50Mahasiswa_StepByStep.xlsx")
print("===================================")
