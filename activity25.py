




obsessive = " obsessive person or behavior is characterized by \n \
      thinking about something, someone, or doing an activity too much,\n \
          constantly, or to an unreasonable and unhealthy degree"
takeo_saeki = ["The husband", "Source of the Curse", obsessive]
ju_on = ["Kayako Saeki", "Toshio Saeki", takeo_saeki]
japanese = ["Gannibal", ju_on, "Never after Dark"]



military_doctor = "The female lead is a doctor who was sent to aid the soldiers\n \
                    who were sent on a battle field"
hye_kyo = ["Doctor", military_doctor, "Workaholic"] #lvl3
descendants_of_the_sun = [hye_kyo, "Jong Ki", "Dae-Yong"] #lvl2
korean = ["Business Proposal", descendants_of_the_sun, "Strong Woman"] #lvl1
series = {"Romance":korean, "Horror":japanese, "Action":"American"}

print(series["Romance"][1][0])

print(series["Horror"][1][2][2])