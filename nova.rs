#[no_mangle]
pub extern "C" fn buffer(len: usize) -> *mut u8 {
    Box::into_raw(vec![0u8; len].into_boxed_slice()) as *mut u8
}

fn matches(data: &str) -> u32 {
    let mut fields = data.split('\0');
    let body = fields.next().unwrap_or_default();
    fields.filter(|word| !word.is_empty() && body.contains(*word)).count() as u32
}

/// # Safety
/// Pass the pointer and length returned by buffer exactly once.
#[no_mangle]
pub unsafe extern "C" fn rank(ptr: *mut u8, len: usize) -> u32 {
    let input = Box::from_raw(std::ptr::slice_from_raw_parts_mut(ptr, len));
    std::str::from_utf8(&input).map(matches).unwrap_or(0)
}

#[test]
fn search_terms() {
    assert_eq!(matches("esp32 mit 3,3 volt\0esp32\0volt"), 2);
    assert_eq!(matches("gerät\0buch"), 0);
}
