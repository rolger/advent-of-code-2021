package adventofcode;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import org.junit.jupiter.api.Disabled;
import org.junit.jupiter.api.Test;

// https://adventofcode.com/2026
class AdventOfCodeDay1 {
    private final HashMap<Integer, Integer> result = new HashMap<>();

    @Test
    void findNumberWithMostOccurrences() {
        var input = List.of(1, 3, 1, 1, 3, 4, 5, 5, 5, 10);

        var s = compute(input, Comparator.reverseOrder());
        assertThat(s).contains(5, 1, 3 );
    }

    List<Integer> compute(List<Integer> input, Comparator<Integer> comp) {
        for (int n : input) {
        if (result.containsKey(n)) {
            result.put(n, result.get(n) + 1);
        } else {
            result.put(n, 1);
        }}

        var s = result.entrySet().stream()
            .sorted(Map.Entry.comparingByValue(comp))
            .limit(3)
            .map(e->e.getKey())
            .toList();


        return s;
    }

    @Test
    public void mostFrequentNumbers() {
        List<Integer> input = FileReader.readRawInput(1, s -> Integer.parseInt(s));

        List<Integer> s = compute(input, Comparator.reverseOrder());
        assertThat(s).contains(914, 162, 354 );
        assertThat(52416072).isEqualTo(914 * 162 * 354);
    }

    @Test
    public void leastFrequentNumbers() {
        List<Integer> input = FileReader.readRawInput(1, s -> Integer.parseInt(s));

        List<Integer> s = compute(input, Comparator.naturalOrder());
        assertThat(s).contains(112, 332, 589 );
        assertThat(21901376).isEqualTo(112 * 332 * 589);
    }

}
