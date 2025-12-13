from functools import cache
from itertools import combinations

class Machine:
    # -----------------------------------------------------
    # Configuration
    # -----------------------------------------------------

    def __init__(self, light_target, joltage_target, buttons):
        self.light_target   = light_target
        self.joltage_target = joltage_target
        self.buttons        = buttons
        self.patterns       = self._build_button_combination_patterns()


    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def fewest_presses_to_joltage_target(self):
        target     = self.joltage_target
        fewest     = self._build_target_from_patterns(tuple(target))
        return fewest

    def fewest_presses_to_light_target(self):
        target    = self._convert_light_target_to_binary()
        buttons   = self._convert_buttons_to_binary()
        solutions = self._find_light_target_solutions(target, buttons)
        return min([len(s) for s in solutions])


    # ========= LIGHT HELPERS =============================

    def _convert_buttons_to_binary(self):
        digits     = len(self.light_target)
        signatures = self._convert_buttons_to_signatures(digits)
        buttons    = [int("".join(str(s) for s in sig), 2) for sig in signatures]
        return buttons

    def _convert_light_target_to_binary(self):
        digits = self.light_target.replace(".", "0").replace("#", "1")
        return int(digits, 2)

    def _find_light_target_solutions(self, target, buttons):
        solutions = set()
        for i in range(1, len(buttons)):
            for idxs in combinations(range(len(buttons)), i):
                state = 0
                for idx in idxs:
                    state ^= buttons[idx]
                if state == target:
                    idxs = list(idxs)
                    idxs.sort()
                    solutions.add(tuple(idxs))
        return list(solutions)


    # ========= JOLTAGE HELPERS ===========================

    def _build_button_combination_patterns(self):
        patterns   = {}
        target     = self.joltage_target
        signatures = self._convert_buttons_to_signatures(len(target))
        btn_len    = len(signatures)
        digit_len  = len(signatures[0])
        for combo_len in range(btn_len + 1):
            for btn_idxs in combinations(range(btn_len), combo_len):
                key = [0] * digit_len
                for btn_idx in btn_idxs:
                    for i, n in enumerate(signatures[btn_idx]):
                        key[i] += n
                key1 = tuple([i % 2 for i in key])
                key2 = tuple(key)
                if key1 not in patterns:
                    patterns[key1] = {}
                if key2 not in patterns[key1]:
                    patterns[key1][key2] = combo_len
        return patterns

    @cache
    def _build_target_from_patterns(self, target):
        if len(target) > 0 and sum(target) > 0:
            presses = 1000000000
            key     = tuple([i % 2 for i in target])
            if key in self.patterns:
                for pattern, cost in self.patterns[key].items():
                    comps    = list(zip(pattern, target))
                    has_room = all(pn <= tn for pn, tn in comps)
                    if has_room:
                        new_target  = [(tn - pn) // 2 for pn, tn in comps]
                        new_presses = cost + (2 * self._build_target_from_patterns(tuple(new_target)))
                        if new_presses < presses:
                            presses = new_presses
            return presses
        return 0


    # ========= COMMON HELPERS ============================

    def _convert_buttons_to_signatures(self, digits):
        signatures = []
        for idxs in self.buttons:
            sig = self._convert_button_idxs_to_signature(idxs, digits)
            signatures.append(sig)
        return signatures

    def _convert_button_idxs_to_signature(self, idxs, digits):
        val = []
        for idx in range(digits):
            if idx in idxs:
                val.append(1)
            else:
                val.append(0)
        return val