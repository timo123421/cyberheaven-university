// STATUS: Source-only — NOT compiled or mechanically checked on this machine (toolchain not installed)
// Course: PRG-122 / PRG-221 (Memory-Safe Rust & Verus Formal Verification)
// Scope: Defensive wire-format telemetry frame parser with Verus pre/postconditions
//        and an audited C-ABI FFI boundary enforcing explicit SAFETY invariants.

#![forbid(unsafe_op_in_unsafe_fn)]
#![no_std]

/// Fixed wire header length in bytes:
///   [0]     version: u8 (must equal PROTOCOL_VERSION)
///   [1]     flags: u8   (upper 4 reserved bits must be zero)
///   [2..4]  payload_len: u16 (big-endian, <= MAX_PAYLOAD_LEN)
///   [4..8]  seq_num: u32 (big-endian)
pub const HEADER_LEN: usize = 8;
pub const PROTOCOL_VERSION: u8 = 1;
pub const RESERVED_FLAGS_MASK: u8 = 0xF0;
pub const MAX_PAYLOAD_LEN: usize = 1024;
pub const MAX_FRAME_LEN: usize = HEADER_LEN + MAX_PAYLOAD_LEN;

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
#[repr(C)]
pub struct FrameHeader {
    pub version: u8,
    pub flags: u8,
    pub payload_len: u16,
    pub seq_num: u32,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct ParsedFrame<'a> {
    pub header: FrameHeader,
    pub payload: &'a [u8],
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
#[repr(i32)]
pub enum ParseError {
    TruncatedHeader = -1,
    UnsupportedVersion = -2,
    ReservedFlagsSet = -3,
    PayloadTooLarge = -4,
    TruncatedPayload = -5,
    NullPointer = -6,
    InputTooLarge = -7,
    UnalignedPointer = -8,
}

// =============================================================================
// Verus Specification Layer (compiled when invoked under the Verus verifier)
// =============================================================================
#[cfg(verus_keep_ghost)]
use vstd::prelude::*;

#[cfg(verus_keep_ghost)]
verus! {

pub open spec fn spec_u16_be(b0: u8, b1: u8) -> u16 {
    ((b0 as u16) << 8) | (b1 as u16)
}

pub open spec fn spec_u32_be(b0: u8, b1: u8, b2: u8, b3: u8) -> u32 {
    ((b0 as u32) << 24) | ((b1 as u32) << 16) | ((b2 as u32) << 8) | (b3 as u32)
}

pub open spec fn spec_valid_frame_bytes(buf: Seq<u8>) -> bool {
    buf.len() >= HEADER_LEN
        && buf[0] == PROTOCOL_VERSION
        && (buf[1] & RESERVED_FLAGS_MASK) == 0
        && (spec_u16_be(buf[2], buf[3]) as nat) <= (MAX_PAYLOAD_LEN as nat)
        && buf.len() >= HEADER_LEN + (spec_u16_be(buf[2], buf[3]) as nat)
}

/// Verified zero-copy frame parser.
/// Guarantees panic-freedom, exact bounds checking, and faithful slice projection.
pub fn parse_frame_verified<'a>(buf: &'a [u8]) -> (res: Result<ParsedFrame<'a>, ParseError>)
    ensures
        match res {
            Ok(frame) => {
                spec_valid_frame_bytes(buf@)
                    && frame.header.version == PROTOCOL_VERSION
                    && (frame.header.flags & RESERVED_FLAGS_MASK) == 0
                    && (frame.header.payload_len as usize) <= MAX_PAYLOAD_LEN
                    && frame.header.seq_num == spec_u32_be(buf[4], buf[5], buf[6], buf[7])
                    && frame.payload@.len() == (frame.header.payload_len as nat)
                    && frame.payload@ == buf@.subrange(
                        HEADER_LEN as int,
                        (HEADER_LEN + frame.header.payload_len as usize) as int,
                    )
            }
            Err(_) => !spec_valid_frame_bytes(buf@),
        },
{
    if buf.len() < HEADER_LEN {
        return Err(ParseError::TruncatedHeader);
    }
    let version = buf[0];
    if version != PROTOCOL_VERSION {
        return Err(ParseError::UnsupportedVersion);
    }
    let flags = buf[1];
    if (flags & RESERVED_FLAGS_MASK) != 0 {
        return Err(ParseError::ReservedFlagsSet);
    }
    let payload_len: u16 = ((buf[2] as u16) << 8) | (buf[3] as u16);
    let payload_len_usize = payload_len as usize;
    if payload_len_usize > MAX_PAYLOAD_LEN {
        return Err(ParseError::PayloadTooLarge);
    }
    let total_needed = HEADER_LEN + payload_len_usize;
    if buf.len() < total_needed {
        return Err(ParseError::TruncatedPayload);
    }
    let seq_num: u32 = ((buf[4] as u32) << 24)
        | ((buf[5] as u32) << 16)
        | ((buf[6] as u32) << 8)
        | (buf[7] as u32);
    let payload = &buf[HEADER_LEN..total_needed];
    Ok(ParsedFrame {
        header: FrameHeader {
            version,
            flags,
            payload_len,
            seq_num,
        },
        payload,
    })
}

/// Ghost proof lemma: parsing any valid frame never over-reads past MAX_FRAME_LEN.
pub proof fn lemma_parsed_frame_bounded(buf: Seq<u8>)
    requires
        spec_valid_frame_bytes(buf),
    ensures
        HEADER_LEN + (spec_u16_be(buf[2], buf[3]) as nat) <= (MAX_FRAME_LEN as nat),
{
    // Discharged directly by linear arithmetic from spec_valid_frame_bytes and MAX_FRAME_LEN.
}

} // verus!

// =============================================================================
// Standard Rust Safe Parser (identical semantics when built with standard rustc)
// =============================================================================
#[cfg(not(verus_keep_ghost))]
pub fn parse_frame<'a>(buf: &'a [u8]) -> Result<ParsedFrame<'a>, ParseError> {
    if buf.len() < HEADER_LEN {
        return Err(ParseError::TruncatedHeader);
    }
    let version = buf[0];
    if version != PROTOCOL_VERSION {
        return Err(ParseError::UnsupportedVersion);
    }
    let flags = buf[1];
    if (flags & RESERVED_FLAGS_MASK) != 0 {
        return Err(ParseError::ReservedFlagsSet);
    }
    let payload_len = u16::from_be_bytes([buf[2], buf[3]]);
    let payload_len_usize = usize::from(payload_len);
    if payload_len_usize > MAX_PAYLOAD_LEN {
        return Err(ParseError::PayloadTooLarge);
    }
    let total_needed = HEADER_LEN
        .checked_add(payload_len_usize)
        .ok_or(ParseError::PayloadTooLarge)?;
    if buf.len() < total_needed {
        return Err(ParseError::TruncatedPayload);
    }
    let seq_num = u32::from_be_bytes([buf[4], buf[5], buf[6], buf[7]]);
    Ok(ParsedFrame {
        header: FrameHeader {
            version,
            flags,
            payload_len,
            seq_num,
        },
        payload: &buf[HEADER_LEN..total_needed],
    })
}

// =============================================================================
// Audited C-ABI FFI Shim (Strictly Isolated `unsafe` Boundary)
// =============================================================================

/// Parse an immutable raw C buffer into `out_header`, returning 0 on success or a
/// negative `ParseError` code on validation failure.
///
/// # Safety
/// Callers across the C FFI boundary MUST guarantee:
/// 1. `data` is non-null and valid for reads of `len` contiguous bytes for the duration
///    of this call, and `len <= MAX_FRAME_LEN`.
/// 2. `out_header` is non-null, properly aligned for `FrameHeader`, valid for writes,
///    and does not alias `[data, data + len)`.
#[no_mangle]
#[cfg(not(verus_keep_ghost))]
pub unsafe extern "C" fn chu_parse_frame_ffi(
    data: *const u8,
    len: usize,
    out_header: *mut FrameHeader,
) -> i32 {
    if data.is_null() || out_header.is_null() {
        return ParseError::NullPointer as i32;
    }
    if len > MAX_FRAME_LEN {
        return ParseError::InputTooLarge as i32;
    }
    if (out_header as usize) % core::mem::align_of::<FrameHeader>() != 0 {
        return ParseError::UnalignedPointer as i32;
    }

    // SAFETY: Caller contract guarantees `data` points to `len` readable bytes
    // (bounded above by MAX_FRAME_LEN <= isize::MAX) that are not mutated during this call.
    let slice: &[u8] = unsafe { core::slice::from_raw_parts(data, len) };

    match parse_frame(slice) {
        Ok(parsed) => {
            // SAFETY: `out_header` was checked for non-null and alignment above, and caller
            // contract guarantees exclusive write validity without aliasing `data`.
            unsafe {
                core::ptr::write(out_header, parsed.header);
            }
            0
        }
        Err(code) => code as i32,
    }
}

#[cfg(all(test, not(verus_keep_ghost)))]
mod tests {
    use super::*;

    #[test]
    fn valid_frame_parses_cleanly() {
        let raw = [1u8, 0x05, 0x00, 0x04, 0x00, 0x00, 0x00, 0x2A, 0xDE, 0xAD, 0xBE, 0xEF];
        let parsed = parse_frame(&raw).expect("valid frame");
        assert_eq!(parsed.header.version, 1);
        assert_eq!(parsed.header.flags, 0x05);
        assert_eq!(parsed.header.payload_len, 4);
        assert_eq!(parsed.header.seq_num, 42);
        assert_eq!(parsed.payload, &[0xDE, 0xAD, 0xBE, 0xEF]);
    }

    #[test]
    fn rejects_reserved_flags_and_truncation() {
        let bad_flags = [1u8, 0x80, 0x00, 0x00, 0, 0, 0, 1];
        assert_eq!(parse_frame(&bad_flags), Err(ParseError::ReservedFlagsSet));
        let truncated = [1u8, 0x00, 0x00, 0x10, 0, 0, 0, 1, 0xAA];
        assert_eq!(parse_frame(&truncated), Err(ParseError::TruncatedPayload));
    }

    #[test]
    fn ffi_shim_rejects_null_and_copies_header() {
        let raw = [1u8, 0x01, 0x00, 0x02, 0x00, 0x00, 0x01, 0x00, 0x11, 0x22];
        let mut hdr = FrameHeader {
            version: 0,
            flags: 0,
            payload_len: 0,
            seq_num: 0,
        };
        let err_rc = unsafe { chu_parse_frame_ffi(core::ptr::null(), raw.len(), &mut hdr) };
        assert_eq!(err_rc, ParseError::NullPointer as i32);

        let unaligned_ptr = ((&mut hdr as *mut FrameHeader as usize) + 1) as *mut FrameHeader;
        let align_rc = unsafe { chu_parse_frame_ffi(raw.as_ptr(), raw.len(), unaligned_ptr) };
        assert_eq!(align_rc, ParseError::UnalignedPointer as i32);

        let ok_rc = unsafe { chu_parse_frame_ffi(raw.as_ptr(), raw.len(), &mut hdr) };
        assert_eq!(ok_rc, 0);
        assert_eq!(hdr.seq_num, 256);
        assert_eq!(hdr.payload_len, 2);
    }
}
