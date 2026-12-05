use std::fs;
use std::iter;
use counter::Counter;

fn main() {
    let contents = fs::read_to_string("src/bin/day2/data.txt")
        .expect("Should have been able to read the file");

    let path = "roygbv";
    let counter = contents.chars().collect::<Counter<_>>();
    println!("{:?}", counter);
    let mut program: Vec<char> = iter::repeat_n('r', *counter.get(&'r').unwrap()).collect();
    for c in path[1..].chars().rev().collect::<Vec<char>>() {
        program.extend(iter::repeat_n(c, *counter.get(&c).unwrap_or(&0)));
    }
    // println!("{:?}", program);
    let mut pos = 0;
    let mut result = 0;
    for c in program {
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
