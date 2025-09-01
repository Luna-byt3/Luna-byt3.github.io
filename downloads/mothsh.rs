use std::io::{self, Write};
fn main() {
    let mut line = String::new();
    loop {
        print!("moth> ");
        io::stdout().flush().unwrap();
        line.clear();
        if io::stdin().read_line(&mut line).unwrap() == 0 { break; }
        if line.trim() == "exit" { break; }
    }
}
