use std::fs;

fn main() {
    let contents = fs::read_to_string("src/bin/day2/data.txt")
        .expect("Should have been able to read the file");

    let path = "roygbv";
    let program = contents;
    let mut pos = 0;
    let mut result = 0;
    for c in program.chars() {
        let index = path.chars().position(|i| i == c).unwrap();
        if index > pos {
            result += index - pos;
        }
        else {
            result += path.len() - pos + index;
        }
        pos = index;
    }

    println!("{}", result);
}
