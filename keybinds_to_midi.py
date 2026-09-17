import time

import pygame.midi

NOTES: list[str] = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

def get_note(number: int) -> str:
    return NOTES[number%12]

def play_recording(file_name: str) -> None:
    with open(f"piano_recordings/{file_name}", 'r') as file:
        lines: list[str] = file.readlines()
        file.close()

    notes_to_play: list[tuple[int, int, float]] = []

    last_time_slept: float = 0

    for line in lines:
        line: str = line.replace("\n", "")
        line_split: list[str] = line.split(" ")
        note: tuple[int, int, float] = (int(line_split[0]), int(line_split[1]), (int(line_split[2])/1000) - last_time_slept)
        last_time_slept: float = int(line_split[2])/1000
        notes_to_play.append(note)

    print(f'Total file dutation for {file_name}: {last_time_slept}s')
    print('Starting playback')

    pygame.midi.init()
    player: pygame.midi.Output = pygame.midi.Output(pygame.midi.get_default_output_id())
    player.set_instrument(0)

    time_since_start: float = 0

    for playing_note in notes_to_play:
        note_to_play: int = playing_note[0]
        velocity: int = playing_note[1]
        time_to_sleep: float = playing_note[2]
        time_since_start += time_to_sleep
        time.sleep(time_to_sleep)
        if velocity > 0:
            print(f'Playing note {note_to_play} ({get_note(note_to_play)}) ({time_since_start}s / {last_time_slept}s | {round(time_since_start/last_time_slept*100, 3)}% done)')
        player.note_on(note_to_play, velocity) if velocity > 0 else player.note_off(note_to_play, velocity)

    del player
    pygame.midi.quit()

    print('Ended playback')

if __name__ == "__main__":
    file_name = "piano_recording_23-08-2026-20-01-57.txt"

    play_recording(file_name)
