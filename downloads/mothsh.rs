use std::io::{self, Write};
fn main() {
    let mut line = String::new();
    loop {
        print!("moth> ");
        io::stdout().flush().unwrap();
        line.clear();
        if io::stdin().read_line(&mut line).unwrap() == 0 { break; }
        match line.split_whitespace().next() {
            Some("exit") => break,
            Some("pwd") => println!("{}", std::env::current_dir().unwrap().display()),
            Some(_) => eprintln!("unknown builtin"),
            None => (),
        }
    }
}
