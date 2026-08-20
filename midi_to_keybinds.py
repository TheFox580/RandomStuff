import pygame.midi
import keyboard, mouse
import datetime

RECORD_KEYS = True #Sets if you want your keys to be recorded

keymap = {
    36: 't',
    37: 'enter',
    38: 'g',
    47: 'ctrl',
    48: 'shift',
    50: 'a',
    51: 'w',
    52: 's',
    53: 'd',
    54: 'e',
    55: 'space',
    76: 'mouse_left_inv',
    77: 'mouse_down_inv',
    78: 'mouse_up_inv',
    79: 'mouse_right_inv',
    82: 'mouse_up',
    81: 'mouse_left',
    83: 'mouse_down',
    84: 'mouse_right',
    85: 'click_left',
    87: 'click_middle',
    90: 'click_right',
    92: 'scroll_up',
    94: 'scroll_down',
    95: 'esc',
    96: 'backspace',
}

def get_devices() -> list[tuple[int, tuple[bytes, bytes, int, int, int]]]:
    devices: list[tuple[int, tuple[bytes, bytes, int, int, int]]] = []
    for i in range(pygame.midi.get_count()):
        devices.append((i, pygame.midi.get_device_info(i)))

    return devices

def get_key_pressed(piano_key:int):
    if piano_key not in keymap.keys():
        return f"Error: Key {piano_key} not found. Ignoring."

    return keymap[piano_key]


def read_input(input_device: pygame.midi.Input):
    now = datetime.datetime.now()
    start_time = now.strftime('piano_recording_%d-%m-%Y-%H-%M-%S')
    if RECORD_KEYS:
        print("starting " + start_time)
        with open(start_time + ".txt", "w") as f:
            f.close() #Initialise file
    while True:
        if input_device.poll():
            event = input_device.read(1)[0]

            data = event[0]
            timestamp = event[1]

            note = data[1]
            velocity = data[2]
            pressed = True if velocity == 100 else False
            key = get_key_pressed(note)

            if RECORD_KEYS:
                with open(start_time + ".txt", "a") as f:
                    f.write(f"{note} {velocity} {timestamp}\n")
                    f.close()

            if key.startswith("Error"):
                print(key)
            elif key.startswith("mouse"):
                if pressed:
                    print(f"Mouse movement start: {key}")
                    if key == "mouse_up":
                        mouse.move(0, -250, absolute=False)
                    elif key == "mouse_down":
                        mouse.move(0, 250, absolute=False)
                    elif key == "mouse_left":
                        mouse.move(-1000, 0, absolute=False)
                    elif key == "mouse_right":
                        mouse.move(1000, 0, absolute=False)
                    elif key == "mouse_up_inv":
                        mouse.move(0, -25, absolute=False)
                    elif key == "mouse_down_inv":
                        mouse.move(0, 25, absolute=False)
                    elif key == "mouse_left_inv":
                        mouse.move(-25, 0, absolute=False)
                    elif key == "mouse_right_inv":
                        mouse.move(25, 0, absolute=False)
                else:
                    print(f"Mouse movement end: {key}")
            elif key.startswith("click"):
                if pressed:
                    print(f"Mouse press: {key}")
                    if key == "click_left":
                        mouse.press(mouse.LEFT)
                    elif key == "click_middle":
                        mouse.press(mouse.MIDDLE)
                    elif key == "click_right":
                        mouse.press(mouse.RIGHT)
                else:
                    print(f"Mouse release: {key}")
                    if key == "click_left":
                        mouse.release(mouse.LEFT)
                    elif key == "click_middle":
                        mouse.release(mouse.MIDDLE)
                    elif key == "click_right":
                        mouse.release(mouse.RIGHT)
            elif key.startswith("scroll"):
                if pressed:
                    print(f"Mouse movement start: {key}")
                    if key == "scroll_up":
                        mouse.wheel(1)
                    elif key == "scroll_down":
                        mouse.wheel(-1)
                else:
                    print(f"Mouse movement end: {key}")
            else:
                if pressed:
                    print(f"Key pressed: {key}")
                    keyboard.press(key)
                else:
                    print(f"Key released: {key}")
                    keyboard.release(key)

if __name__ == '__main__':
    pygame.midi.init()
    print(get_devices())

    # Uncomment when you know which one to use
    #my_input = pygame.midi.Input(THE ID OF THE DEVICE YOU WANT TO USE AS A MIDI KEYBOARD)
    #read_input(my_input)
