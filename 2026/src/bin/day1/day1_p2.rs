use std::fs;
use counter::Counter;

fn main() {
    let contents = fs::read_to_string("src/bin/day1/data.txt")
        .expect("Should have been able to read the file");

    let num_counts = contents.lines().collect::<Counter<&str>>();
    let result: i64 = num_counts.k_most_common_ordered(num_counts.len()).into_iter().rev().take(3).collect::<Vec<_>>().into_iter().map(|x| x.0.parse::<i64>().unwrap()).collect::<Vec<_>>().iter().product();

    println!("{:?}", result);
}
