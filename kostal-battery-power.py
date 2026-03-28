import tkinter as tk
from tkinter import ttk

DATA = {
    "Inverters": {
        "PLENTICORE G3 (MultiPhase)": {
            "S G3-4.0": {"max_i": 17, "max_p": 4.0}, "S G3-5.5": {"max_i": 17, "max_p": 5.5},
            "S G3-7.0": {"max_i": 17, "max_p": 7.0}, "M G3-8.5": {"max_i": 30, "max_p": 8.5},
            "M G3-10": {"max_i": 30, "max_p": 10.0}, "M G3-12.5": {"max_i": 30, "max_p": 12.5},
            "L G3-15": {"max_i": 30, "max_p": 15.0}, "L G3-17.5": {"max_i": 30, "max_p": 17.5},
            "L G3-20": {"max_i": 30, "max_p": 20.0}
        },
        "PLENTICORE MP G3 (MonoPhase)": {
            "MP S G3-3.0": {"max_i": 17, "max_p": 3.0}, "MP S G3-3.6": {"max_i": 17, "max_p": 3.6},
            "MP S G3-4.0": {"max_i": 17, "max_p": 4.0}, "MP M G3-5.0": {"max_i": 17, "max_p": 5.0}
        }
    },
    "Batteries": {
        "KOSTAL (HELIVOR HV)": {
            "max_i_bat": 50,
            "sizes": {
                "6.4 kWh": 128, "9.6 kWh": 192, "12.8 kWh": 256, "16 kWh": 320,
                "19.2 kWh": 384, "22.4 kWh": 448, "25.6 kWh": 512, "28.8 kWh": 576
            }
        },
        "AXITEC (AXIstorage Li SV1)": {
            "max_i_bat": 40,
            "sizes": {
                "SV1 10.1": 144, "SV1 13.5": 192, "SV1 16.9": 240, "SV1 20.2": 288, "SV1 23.6": 336
            }
        },
        "AXITEC (AXIstorage Li SV2)": {
            "max_i_bat": 40,
            "sizes": {
                "SV2 6.7": 192, "SV2 10.1": 288, "SV2 13.5": 384, "SV2 16.9": 480
            }
        },
        "BYD (Battery-Box HVS+)": {
            "max_i_bat": 25,
            "sizes": {
                "HVS 5.1": 205, "HVS 7.7": 307, "HVS 10.2": 410, "HVS 12.8": 512
            }
        },
        "BYD (Battery-Box HVM+)": {
            "max_i_bat": 50,
            "sizes": {
                "HVM 8.3": 153, "HVM 11.0": 204, "HVM 13.8": 256, "HVM 16.6": 307, "HVM 19.3": 358, "HVM 22.1": 409
            }
        },
        "Dyness (Tower Pro)": {
            "max_i_bat": 37,
            "sizes": {
                "T7": 192, "T11": 288, "T15": 384, "T19": 480, "T23": 576
            }
        },
        "Pylontech (Force H2)": {
            "max_i_bat": 18.5,
            "sizes": {
                "H2 7.1": 192, "H2 10.6": 288, "H2 14.2": 384, "H2 17.8": 480
            }
        },
        "Pylontech (Force H3)": {
            "max_i_bat": 50,
            "sizes": {
                "H3 10.2": 205, "H3 15.4": 307, "H3 20.5": 410, "H3 25.6": 512, "H3 30.7": 614
            }
        }
    }
}

class PlenticoreCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Kostal PLENTICORE Battery Power Calculator")
        self.root.geometry("600x500")

        style = {'padx': 15, 'pady': 5}

        # Inverter Dropdown
        tk.Label(root, text="Step 1: Select PLENTICORE Model", font=('Arial', 10, 'bold')).pack(**style)
        self.in_var = tk.StringVar()
        in_list = [f"{p}: {m}" for p, ms in DATA["Inverters"].items() for m in ms]
        self.in_cb = ttk.Combobox(root, textvariable=self.in_var, values=in_list, width=60, state="readonly")
        self.in_cb.pack(**style)
        self.in_cb.bind("<<ComboboxSelected>>", self.calculate)

        # Manufacturer Dropdown
        tk.Label(root, text="Step 2: Select Battery Manufacturer", font=('Arial', 10, 'bold')).pack(**style)
        self.mfg_var = tk.StringVar()
        self.mfg_cb = ttk.Combobox(root, textvariable=self.mfg_var, values=list(DATA["Batteries"].keys()), width=60, state="readonly")
        self.mfg_cb.pack(**style)
        self.mfg_cb.bind("<<ComboboxSelected>>", self.update_sizes)

        # Size Dropdown
        tk.Label(root, text="Step 3: Select Battery Type/Size", font=('Arial', 10, 'bold')).pack(**style)
        self.size_var = tk.StringVar()
        self.size_cb = ttk.Combobox(root, textvariable=self.size_var, width=60, state="readonly")
        self.size_cb.pack(**style)
        self.size_cb.bind("<<ComboboxSelected>>", self.calculate)

        # Output Results
        self.res_lbl = tk.Label(root, text="Select options to calculate power...", font=('Courier', 11), bg="#f0f0f0", relief="sunken", justify="left", padx=10, pady=10)
        self.res_lbl.pack(pady=20, fill="x", padx=20)

    def update_sizes(self, event):
        mfg = self.mfg_var.get()
        self.size_cb['values'] = list(DATA["Batteries"][mfg]["sizes"].keys())
        self.size_cb.set('')
        self.calculate()

    def calculate(self, event=None):
        if not (self.in_var.get() and self.mfg_var.get() and self.size_var.get()):
            return

        # Parse data
        p_key, m_key = self.in_var.get().split(": ")
        mfg = self.mfg_var.get()
        size = self.size_var.get()

        # Get values
        i_inv = DATA["Inverters"][p_key][m_key]["max_i"]
        p_inv_max = DATA["Inverters"][p_key][m_key]["max_p"]
        i_bat = DATA["Batteries"][mfg]["max_i_bat"]
        v_nom = DATA["Batteries"][mfg]["sizes"][size]

        # Power Calculation
        i_limit = min(i_inv, i_bat)
        p_calc = (v_nom * i_limit) / 1000.0
        p_final = min(p_calc, p_inv_max)
        if p_calc < p_inv_max:
           capped = ""
        else:
           capped = "(Capped by Inverter)"

        # Display
        phase_info = "Single-Phase (MP)" if "MP" in p_key else "Three-Phase"
        result = (f"System: {m_key} ({phase_info}) - {p_inv_max} kW\n"
                  f"Battery: {mfg} - {size}\n"
                  f"--------------------------------------\n"
                  f"Nominal Voltage:   {v_nom} V\n"
                  f"Current Limit:     {i_limit} A (Min of Inv/Bat)\n"
                  f"Theoretical Power: {p_calc:.2f} kW\n"
                  f"Actual Max Power:  {p_final:.2f} kW {capped}")
        self.res_lbl.config(text=result)

if __name__ == "__main__":
    root = tk.Tk()
    app = PlenticoreCalculator(root)
    root.mainloop()
