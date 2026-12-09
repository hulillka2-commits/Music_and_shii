import customtkinter as ctk


class Slider(ctk.CTkSlider):
    def __init__(self, app, value, minn, maxx, command, text):
        super().__init__(app)
        self.app = app
        self.value = value
        self.minn = minn
        self.maxx = maxx
        self.command = command
        self.text = text
        
        self.label = ctk.CTkLabel(master = app, text = text)
        self.slider = ctk.CTkSlider(master = app, from_ = minn, to = maxx, command = command)
        self.slider.set(value)
        
        self.label.pack()
        self.slider.pack()

        

class UI(ctk.CTk):
    def __init__(self, syn):
        super().__init__()
        self.syn = syn
        
        self.geometry('600x600')

        lpf_slider = Slider(self, syn.lpf, 0, 1, self.change_lpf, 'lpf',)
        amp_slider = Slider(self, syn.amp, 0, 1, self.change_amp, 'amp',)

        

    def change_lpf(self, value):
        self.syn.set_lpf(value)
        
    def change_amp(self, value):
        self.syn.set_amp(value)


# app = ctk.CTk()
# app.geometry("800x600")
# app.title('Syn UI')

# ctk.set_appearance_mode("system")
# ctk.set_default_color_theme("gold")

# # tk_textbox = ctk.CTkTextbox(app, activate_scrollbars=False)
# # tk_textbox.grid(row=0, column=0, sticky="nsew")

# # ctk_textbox_scrollbar = ctk.CTkScrollbar(app, command=tk_textbox.yview)
# # ctk_textbox_scrollbar.grid(row=0, column=1, sticky="ns")
# # tk_textbox.configure(yscrollcommand=ctk_textbox_scrollbar.set)


# def slider_event(value):
#     print(value)

# slider = ctk.CTkSlider(app, from_=0, to=100, command=slider_event, orientation='vertical',
#                        button_length = 10,
#                        hover = False)




# slider.grid()
# app.mainloop()