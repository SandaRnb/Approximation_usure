from pathlib import Path
import sys

import customtkinter as ctk

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from services import DataLoader


class MachineUsureApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Usure des machines")
        self.geometry("760x420")
        self.minsize(680, 360)

        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self.machines = DataLoader(PROJECT_ROOT / "data").load_machines()
        self.selected_button: ctk.CTkButton | None = None

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkScrollableFrame(self, width=260, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_columnconfigure(0, weight=1)

        self.content = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.content.grid(row=0, column=1, sticky="nsew", padx=24, pady=24)
        self.content.grid_columnconfigure(0, weight=1)

        self._build_sidebar()
        self._build_content()

        if self.machines:
            self.show_machine(self.machines[0])

    def _build_sidebar(self):
        title = ctk.CTkLabel(
            self.sidebar,
            text="Machines",
            font=ctk.CTkFont(size=20, weight="bold"),
            anchor="w",
        )
        title.grid(row=0, column=0, sticky="ew", padx=18, pady=(18, 12))

        for index, machine in enumerate(self.machines, start=1):
            button = ctk.CTkButton(
                self.sidebar,
                text=machine.nom_machine,
                height=38,
                anchor="w",
                command=lambda item=machine: self.show_machine(item),
            )
            button.grid(row=index, column=0, sticky="ew", padx=18, pady=5)
            machine.ui_button = button

    def _build_content(self):
        self.name_label = ctk.CTkLabel(
            self.content,
            text="",
            font=ctk.CTkFont(size=26, weight="bold"),
            anchor="w",
        )
        self.name_label.grid(row=0, column=0, sticky="ew", pady=(0, 8))

        self.type_label = ctk.CTkLabel(
            self.content,
            text="",
            font=ctk.CTkFont(size=15),
            text_color="#475569",
            anchor="w",
        )
        self.type_label.grid(row=1, column=0, sticky="ew", pady=(0, 28))

        self.usure_value_label = ctk.CTkLabel(
            self.content,
            text="",
            font=ctk.CTkFont(size=44, weight="bold"),
            anchor="w",
        )
        self.usure_value_label.grid(row=2, column=0, sticky="ew")

        self.progress = ctk.CTkProgressBar(self.content, height=18)
        self.progress.grid(row=3, column=0, sticky="ew", pady=(10, 22))
        self.progress.set(0)

        self.details_label = ctk.CTkLabel(
            self.content,
            text="",
            font=ctk.CTkFont(size=15),
            justify="left",
            anchor="nw",
        )
        self.details_label.grid(row=4, column=0, sticky="nsew")

    def show_machine(self, machine):
        if self.selected_button is not None:
            self.selected_button.configure(fg_color=ctk.ThemeManager.theme["CTkButton"]["fg_color"])

        self.selected_button = machine.ui_button
        self.selected_button.configure(fg_color="#0f766e")

        usure_percent = machine.taux_usure * 100
        self.name_label.configure(text=machine.nom_machine)
        self.type_label.configure(text=f"Type : {machine.type_machine}")
        self.usure_value_label.configure(text=f"{usure_percent:.1f} %")
        self.progress.set(max(0, min(machine.taux_usure, 1)))
        self.details_label.configure(
            text=(
                f"Capacite de production : {machine.capacite_production:.0f} pieces/jour\n"
                f"Coefficient alpha : {machine.alpha:.4f}\n"
                f"Coefficient beta : {machine.beta:.4f}\n"
                f"Identifiant operateur : {machine.id_operateur}"
            )
        )


def main():
    app = MachineUsureApp()
    app.mainloop()


if __name__ == "__main__":
    main()
