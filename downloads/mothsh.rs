use std::io::{self, Write};
fn main() {
    let mut line = String::new();
    loop {
        print!("moth> ");
        if io::stdout().flush().is_err() { break; }
        line.clear();
        match io::stdin().read_line(&mut line) {
            Ok(0) | Err(_) => break,
            Ok(_) => {}
        }
        match line.trim() {
            "" => {},
            "exit" => break,
            "help" => println!("help pwd exit"),
            "pwd" => match std::env::current_dir() {
                Ok(path) => println!("{}", path.display()),
                Err(e) => eprintln!("{e}"),
            },
            _ => eprintln!("unknown builtin"),
        }
    }
}
