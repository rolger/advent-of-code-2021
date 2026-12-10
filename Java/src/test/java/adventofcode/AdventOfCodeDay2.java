package adventofcode;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.ArrayList;
import java.util.List;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

// https://adventofcode.com/2026
public class AdventOfCodeDay2 {

    private static final String ALL_COLORS = "roygbv";

    @ParameterizedTest
    @CsvSource({
        "o,1",
        "y,2",
        "r,6"
    })   
    public void oneCharProgram(String program, int expectedDistance) {
        List<Integer> result = calcDistances(program);

        assertThat(result).containsExactly(expectedDistance);
    }

        @Test
    public void twoCharsProgram() {
        var program = "ob";

        List<Integer> result = calcDistances(program);

        assertThat(result).containsExactly(1, 3);
    }

    @Test
    public void mixedProgram() {
        var program = "obbvb";

        List<Integer> result = calcDistances(program);

        assertThat(result).containsExactly(1, 3, 6, 1, 5);
    }

    @Test
    public void onlyVProgram() {
        var program = "vvvvvv";
                    
        List<Integer> result = calcDistances(program);

        assertThat(result).containsExactly(5, 6, 6, 6, 6, 6);
    }

    private List<Integer> calcDistances(String program) {
        var commands = program.split("");
        var waypoints = ALL_COLORS;
        var distances = new ArrayList<Integer>();

        waypoints = waypoints.substring(1);
        for (String color : commands) {
            waypoints = waypoints + ALL_COLORS;

            var distance = waypoints.indexOf(color) + 1;
            distances.add(distance);
            waypoints = waypoints.substring(distance);
        }
        
        return distances;
    }

    @ParameterizedTest
    @CsvSource({
        "rrbbyy,rrbbyy,32",
        "vrvbvg,rvvvbg,33"
    })    
    public void maxPath(String program, String expected, int expectedDistance) {            
        var longProgramm = calcLongProgram(program);
        assertThat(longProgramm).isEqualTo(expected);
        assertThat(getDistance(longProgramm)).isEqualTo(expectedDistance);
    }

    private String calcLongProgram(String program) {
        var longProgramm = "";

        var allColors = List.of("r", "v", "b", "g", "y", "o");
        for (String color : allColors) {
            var count = countOccurences(program, color.charAt(0));

            longProgramm = longProgramm + color.repeat(count);
        }
        return longProgramm;
    }

    private static int countOccurences(String s, char c){
        return (int) s.chars().filter(ch -> ch == c).count();
    }

    @Test
    public void readInputFromFile1() {
        List<String> input = FileReader.readRawInput(2, s -> s);

        Integer distance = getDistance(input.get(0));
        assertThat(distance).isEqualTo(3773);
    }

    private Integer getDistance(String input) {
        Integer distance = calcDistances(input).stream()
            .mapToInt(Integer::intValue)
            .sum();
        return distance;
    }

    @Test
    public void readInputFromFile2() {
        List<String> input = FileReader.readRawInput(2, s -> s);

        Integer distance = getDistance(calcLongProgram(input.get(0)));
        assertThat(distance).isEqualTo(6151);
    }
}
