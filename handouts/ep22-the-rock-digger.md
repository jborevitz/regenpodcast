# Ep22 handout: the rock digger

Goes with [episode 22](https://github.com/jborevitz/regenpodcast/blob/main/audio/Ep22-The-Rock-Digger.mp3) of Ground Truth. A concept with estimated loads, 30 December 2026. Nothing has been built.

## Where each design got to

| Design | Main idea | What it taught us |
| --- | --- | --- |
| 4. Mountain Rock Digger | 2 m square, drives any direction, rock box in the middle | Needs a 2.5 m track, which is too much digging |
| 5. Squeeze Digger | One cable shrinks it to 1.5 m and lifts the body 30 cm | Fits a 2.0 m track and saves about 980 m³ of digging |
| 6. Grip Digger | Four hinged plates dig, carry and clear | Lost the 30 cm lift; only 24 cm under the bowl |
| 7. Wedge Module | One corner repeated: 3, 4, 5, 6 wheels or 2 by 3 | Square or 2 by 3 suits the forest track |
| 8. Tree winch and screw forks | Winch on the centre stack, screw in each fork | New: the steering motor spins the fork |

## The winch

![The digger hauling uphill on a rope tied to a big tree](ep22-fig1-tree-winch.jpg)

- **Flat ring drum** round the centre column, 87 cm up, so the rope can leave on any side.
- **Level with the load.** The loaded weight is centred about 90 cm up, so the pull does not tip it.
- **Two straps** to the uphill masts, because the zigzag frame is made to fold.
- **Pulley at the tree** halves the pull at the drum and halves the speed.

| Slope | Rope pull, 400 kg rolling | At the drum with a pulley |
| --- | --- | --- |
| Average track, 10% | 0.8 kN | 0.4 kN |
| Steepest track, 14% (8°) | 0.9 kN | 0.5 kN |
| Open hillside, 24° | 2.0 kN | 1.0 kN |

Plan for 4 kN on the rope, because a jammed wheel could double the pull.

## The fork is the screw

The fork stem is a thread running in a fixed nut. The steering motor turns the whole wheel round and round, and that corner climbs or sinks. One motor does both jobs.

![Left, all four wheels winding together. Right, one wheel winding while three hold](ep22-fig2-winding-forks.jpg)

- **Less than a quarter turn steers**, and moves the height only 3 mm.
- **Each full turn lifts 12 mm**, so 25 turns give 30 cm. It can stop every half turn, 6 mm.
- **Twist needed:** 20 to 32 Nm for a parked tyre, plus about 5 to lift. The steering motor gives about 50.
- **It needs** a slip ring for the wheel motor's power, a turn counter, a brake and hard stops.
- **Main worry:** spinning on one spot digs a hole and wears the tyre. Use rock or a steel plate.

| | All four together | One at a time |
| --- | --- | --- |
| Full 30 cm, at a guessed 10 turns a minute | About 2.5 minutes | About 10 minutes |
| Power | Four motors at once | A quarter of that |
| Grip | All four tyres slip | Three wheels stand and hold |
| Body | Rises level | Leans up to 1.4° with 5 cm steps |
| Best for | Lifting on flat, firm ground | Levelling on a slope or rough track |

Together to lift, one at a time to level. Left-hand threads on two corners cancel the twist. Never wind one corner all the way alone.

With 30 cm of travel, clearance under the bowl goes from 24 to 54 cm, and the load stays level on slopes up to 11°. The tipping angle drops from about 40° to 32° at full height, standing still.

## Safety

- Nobody near the rope, in line with it, or downhill of the machine.
- Wide strap, low on a big living tree that an arborist has checked. Never bare rope or chain.
- Lock the size pins before hauling. Use a brake that holds with the power off.

## Try first

- [ ] Tow a loaded trolley up the steepest part with a crane scale on the rope, and write down the pull
- [ ] Build one corner with a threaded fork and steering motor, load it with 100 kg, and wind it on rock, then on dirt
- [ ] Count the turns, time them, and measure the hole and the motor current

## How the sums were done

Assumed: 300 kg empty with winch and screws, 100 kg of rock, rolling drag at a tenth of the weight, a 40 mm screw rising 12 mm a turn, friction 0.15. The tyre and motor twist come from the earlier forest track design, not a test. An engineer needs to check the winch, straps and screws before anyone hauls rock. The 3D model is `tree-winch-and-screw-forks.html` in this folder: download it and open it in a browser.
