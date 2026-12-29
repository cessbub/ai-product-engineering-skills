---
name: hardware-tuning
description: Use this to tune firmware or settings on a real device in a loop of flash, measure and adjust. Covers ESP32, STM32, Arduino, sensors, motors and PID.
---

# Hardware tuning

Reach a measured target on a real device without damaging it or fooling yourself.

Software forgives a careless loop. Hardware can overheat, wear out or hurt someone, and it gives a slightly different answer every time you ask.

## When to use this

Use this for "tune these parameters", "flash the firmware and test it", "get the sensor readings stable", "reduce the power use of this board", "calibrate the motor", "the PID keeps overshooting", or any ESP32, STM32, Arduino or Raspberry Pi work where results come from an instrument or serial output. For building firmware automatically on every change use ci-pipeline.

## 1. Agree what passing means

Write it before the first run: the measure, the target, how much it may vary, under which conditions, and how many runs in a row must pass. "Settles within 2 degrees of 60 in under 90 seconds, five times out of five, at room temperature" can be checked. "Stable" can't.

## 2. Set the limits

Ask the user, and look in the datasheet for the exact part. Don't use values from memory.

- The highest and lowest safe value for every setting, and for voltage, current, temperature and speed
- What stops it if the software hangs: a fuse, a current limit on the supply, a watchdog, a switch
- How often the memory can be written, since flashing in a loop uses it up
- Which steps are permanent, such as fuses, bootloader changes or locking the chip

A person has to be there whenever something can heat up, move, charge a battery or use mains power. They keep a hand near the switch. Never run those unattended, and never change permanent settings in a loop.

If you can't confirm a safe limit, don't try the value.

## 3. Get back to a known state

1. Identify the board and the port. If more than one is connected, ask which.
2. Save the firmware and settings that are on it now. Check that you can put them back.
3. Build the current version, flash it, and read back its version.
4. Measure without changing anything, at least five times.

Those five runs show how much the result moves by itself. A change smaller than that isn't an improvement.

Check the instrument too: range, units, sample rate, and a reading of something you already know.

## 4. Run the loop

For each round:

1. Say what you expect and why, before you run it.
2. Change one setting, inside the limits.
3. Build and flash. Confirm that the version on the device is the new one, because a failed flash leaves the old one running.
4. Put it in the same starting condition: temperature, charge, position, warm-up time.
5. Measure as many times as in the first test. Save the raw readings.
6. Compare with the best so far and with the normal spread.
7. Keep it or put it back. Write a line in the log.

Use `assets/tuning-log.template.md`. Record the rounds that failed as well, or someone will try them again.

Take big steps first to find the right area, then small ones. If settings affect each other, such as the gains of a controller, use a small planned grid, and say so in the log.

Ask before the first flash, and again before going outside what was agreed. Within the agreed settings and limits, carry on without asking each time.

## 5. Stop when

- it passes the agreed number of times in a row
- a limit is reached, something smells, smokes or sounds wrong, or a reading makes no sense
- five rounds in a row bring nothing better than the normal spread
- the agreed number of rounds or flashes is used up

When it's stuck, stop turning the settings. The cause is probably elsewhere: a loose wire, a noisy supply, the wrong part, timing in the code, or a target the hardware can't reach. Name the measurement that would tell.

## 6. Prove it

Turn it off and on, and test again from cold. Try the edges it'll meet in real life, such as a low battery or a warm room. Try a second device, because settings tuned on one unit often fit only that one.

Then put the final values in the code with the reason and the date, build a clean version, flash it and run the pass test once more.

## What to tell the user

Passed or not, with the number against the target and how many runs. Then the final settings, what made the most difference, and what wasn't tested. If you couldn't reach the device, say that you've measured nothing, and give the exact steps for them to run.
