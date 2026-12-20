---
title: Light into water
---

A kettle supplies the new words. An electric kettle rated at 2 kW takes about three minutes to bring a liter of tap water, which has a mass of 1 kg, to the boil. The heat the kettle supplies in those minutes is one form of {term: energy}, counted in {term: joules}. The rate at which it supplies energy is {term: power}, counted in {term: watts}, and one watt is one joule each second. A 2 kW kettle puts out 2,000 J every second.

How much energy does the water take? That needs a measured number about water: raising 1 kg of water by one degree takes 4,200 J. The degree is a step on the Celsius scale, called one kelvin, K. The number $4{,}200\ \mathrm{J/(kg\,K)}$ is the water's {term: specific heat}. Warming a mass $m$ by a rise $\Delta T$ ($\Delta$ means a change) takes $m\times4200\times\Delta T$, and the units check: kilograms times joules per kilogram-kelvin times kelvins leaves joules. A liter of water heated from 20 °C to the boil at 100 °C, by 80 K, takes $4200\times80=3.4\times10^{5}$ J, which at 2,000 J each second is $3.4\times10^5/2000=170$ s, close to the three minutes observed.

Point the same thought at the sky. Two square meters in sunlight collect twice what one does, so the number worth having is the power for each square meter, the {term: flux}, in watts per square meter. With it measured, the Sun's total output becomes a multiplication.

The instrument is a bottle of water and a kitchen thermometer. Use a dark bottle, or wrap one in black paper, since a dark surface absorbs light where a bright one sends it back, and fill it with 0.5 kg of water. Lay it on its side with its length across the rays, so that the Sun sees a rectangle, the bottle's diameter times its length, and all the light that reaches the water crosses that {term: cross-section}.

:::figure
```fig
return svg(420,190,
  line(170,18,170,68,'s-gold thick'), line(215,18,215,68,'s-gold thick'), line(260,18,260,68,'s-gold thick'),
  text(14,40,'sunlight',{anchor:'start',cls:'small t-gold'}),
  rect(120,72,200,56,'ink'),
  brace(120,150,320,150,'length','bottom'), brace(338,72,338,128,'diameter','right'),
  text(220,105,'water',{cls:'on small'}));
```
The bottle on its side, with {gold: sunlight} falling from above. The area it catches is its length times its diameter.
:::

Stir the water and read the temperature. Leave the bottle in clear midday sun for fifteen minutes, stir again and read again. The water gained $0.5\times4200\times\Delta T$ joules in 900 s, and that energy divided by 900 s is the power it took in. Divide the power by the cross-section in square meters and the result is the flux.

Two errors push the answer low: the bottle reflects some light even when dark, and it loses heat to the air once it is warmer than the air, so start the water at the air's temperature, measured in the shade. A thermometer good to a few tenths of a kelvin gives an uncertainty of about ten percent on a rise of three.

:::try P7
**Before you turn the page.** Fill a dark bottle with 0.5 kg of water, note its sunlit cross-section (length times diameter), and leave it lying across the rays in clear midday sun for fifteen minutes, stirring before each reading. From the temperature rise and 4,200 J/(kg·K), estimate the power for each square meter. Say which way each source of error pushes your answer.

:::hint
Energy gained is $0.5\times4200\times\Delta T$ in joules. Divide by 900 s to get watts.
:::
:::hint
The cross-section is diameter times length, in meters. Divide the power in watts by it.
:::
:::hint
For a 6.5 cm by 20 cm bottle, the cross-section is $0.065\times0.20=0.013$ m². A rise of 3.3 K in 900 s is $0.5\times4200\times3.3/900$ watts.
:::
:::solution
Suppose the water goes from 22.0 °C to 25.3 °C, a rise of 3.3 K. The energy gained is $0.5\times4200\times3.3=6{,}900$ J, and over 900 s that is a power of 7.7 W. For a bottle 6.5 cm across and 20 cm long the cross-section is 0.013 m², so the flux is $7.7/0.013=590$ W/m². You should expect between 300 and 700 W/m². The bottle reflects some light and loses some heat, which both push the figure low. The thermometer's reading error matters most for a small rise: 0.2 K out of 3.3 K is 6 percent.
:::
:::taught
Power per square meter follows from a temperature rise, the mass, the specific heat, the time and the sunlit area, with each step's units checked.
:::
:::
