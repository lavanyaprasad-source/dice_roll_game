import wx
import random


dice = {
    1: (
        "┌─────────┐\n"
        "│         │\n"
        "│    ●    │\n"
        "│         │\n"
        "└─────────┘"
    ),
    2: (
        "┌─────────┐\n"
        "│ ●       │\n"
        "│         │\n"
        "│       ● │\n"
        "└─────────┘"
    ),
    3: (
        "┌─────────┐\n"
        "│ ●       │\n"
        "│    ●    │\n"
        "│       ● │\n"
        "└─────────┘"
    ),
    4: (
        "┌─────────┐\n"
        "│ ●     ● │\n"
        "│         │\n"
        "│ ●     ● │\n"
        "└─────────┘"
    ),
    5: (
        "┌─────────┐\n"
        "│ ●     ● │\n"
        "│    ●    │\n"
        "│ ●     ● │\n"
        "└─────────┘"
    ),
    6: (
        "┌─────────┐\n"
        "│ ●     ● │\n"
        "│ ●     ● │\n"
        "│ ●     ● │\n"
        "└─────────┘"
    )
}

def roll_once():
    return random.randint(1,6)

def roll_many(n):
    result=[]
    freq={i:0 for i in range(1, 7)}

    for r in range(n):
        r=roll_once()
        result.append(r)
        freq[r]+=1

    return result,freq


def on_roll(event):
    n=txt.GetValue()

    if not n.isdigit():
        dlg=wx.MessageDialog(frame,"Enter a valid number!","Error",wx.OK)
        dlg.ShowModal()
        return

    n = int(n)

    if n <= 0:
        dlg =wx.MessageDialog(frame,"Number must be positive!","Error",wx.OK)
        dlg.ShowModal()
        return

    result,freq=roll_many(n)

    # GUI output
    text = "Results:" + str(result) +"\n\nFrequencies:\n"
    for i in freq:
        text+=f"{i}:{freq[i]}\n"

    output.SetLabel(text)
    print("\n----- ASCII DICE OUTPUT -----")
    for i in freq:
        if freq[i]>0:
            print(f"\nFace {i} ({freq[i]} times):")
            print(dice[i])


app=wx.App()

frame=wx.Frame(None, title="Dice Simulator", size=(430, 400))
panel=wx.Panel(frame)

label=wx.StaticText(panel,label="Enter number of rolls:",pos=(20, 20))
txt=wx.TextCtrl(panel,pos=(180, 18),size=(80, 25))

btn=wx.Button(panel, label="Roll Dice",pos=(20, 60))
btn.Bind(wx.EVT_BUTTON, on_roll)

output=wx.StaticText(panel,label="",pos=(20, 110))

frame.Show()
app.MainLoop()