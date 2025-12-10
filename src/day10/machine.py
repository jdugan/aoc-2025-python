class Machine:
    # -----------------------------------------------------
    # Configuration
    # -----------------------------------------------------

    def __init__(self, light_target, joltage_target, button_idxs):
        self.light_target   = light_target
        self.joltage_target = joltage_target
        self.button_idxs    = button_idxs


    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def fewest_presses_to_joltage_target(self):
        target       = self.joltage_target.copy()
        buttons      = self.button_idxs.copy()
        fewest       = 1000000000
        possibles    = [(0, tuple([0 for _ in target]))]
        loops        = 0
        # print(f"Target: {target}, Buttons: {buttons}, Possibles: {possibles}")
        while fewest == 1000000000 and loops < 200:
            loops += 1
            new_possibles = set()
            print("-------------------")
            for (presses, current_state) in possibles:
                tval, tidx, btns = self._compare_states(target, current_state, buttons)
                new_presses = tval - current_state[tidx]
                presses    += new_presses
                print(f"Target: {target}, Current: {current_state}, Low Idx: {tidx}, Low Val: {tval}, Buttons: {btns}")
                for btn in btns:
                    new_state = list(current_state)
                    for idx in btn:
                        new_state[idx] += new_presses
                    if new_state == target:
                        if presses < fewest:
                            fewest = presses
                            break
                    else:
                        new_possibles.add((presses, tuple(new_state)))
            print(f"Possibles after {loops} loops: {len(new_possibles)}")
            possibles = list(new_possibles)
        return fewest

    def fewest_presses_to_light_target(self):
        target    = self._convert_light_target_to_binary()
        buttons   = self._convert_button_idxs_to_binary()
        fewest    = 1000000000
        possibles = [(0, -1, 0)]
        while fewest == 1000000000:
            new_possibles = set()
            for (presses, last_idx, current_state) in possibles:
                presses += 1
                for idx, button in enumerate(buttons):
                    if idx != last_idx:
                        new_state = current_state ^ buttons[idx]
                        if new_state == target:
                            if presses < fewest:
                                fewest = presses
                                break
                        else:
                            new_possibles.add((presses, idx, new_state))
            possibles = list(new_possibles)
        return fewest


    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def _convert_button_idxs_to_binary(self):
        buttons = []
        for idxs in self.button_idxs:
            digits = ["0" for s in self.light_target]
            for idx in idxs:
                digits[idx] = "1"
            button = int("".join(digits), 2)
            buttons.append(button)
        return buttons

    def _convert_button_idxs_to_incrementer(self):
        buttons = []
        for idxs in self.button_idxs:
            incrementer = [0 for _ in self.joltage_target]
            for idx in idxs:
                incrementer[idx] = 1
            buttons.append(incrementer)
        return buttons

    def _convert_light_target_to_binary(self):
        digits = self.light_target.replace(".", "0").replace("#", "1")
        return int(digits, 2)

    def _compare_states(self, target, current_state, buttons):
        handled_idxs = [idx for idx, val in enumerate(current_state) if val >= target[idx]]
        low_val      = 1000000000
        low_idx      = -1
        for idx, val in enumerate(target):
            if idx not in handled_idxs:
                if val < low_val:
                    low_val = val
                    low_idx = idx
        btns = []
        for btn in buttons:
            if low_idx in btn:
                btns.append(btn)
        return (low_val, low_idx, btns)