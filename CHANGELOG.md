# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-05-21

### Added - Phase 1 Complete

#### Core Features
- **Advanced Credential Extraction**: DPAPI + AES-256-GCM decryption
- **Browser Support**: Chrome, Edge, Brave, Opera, Vivaldi, and more
- **Password Recovery**: Decrypts stored passwords from multiple browsers
- **Cookie Theft**: Extracts browser cookies with high-value domain categorization
- **Credit Card Recovery**: Extracts and decrypts stored credit cards
- **Autofill Mining**: Recovers personal data (addresses, phone numbers, emails)
- **Token Detection**: JWT, Bearer, API key identification

#### System Information
- System details gathering
- Hardware information collection
- Network configuration capture
- Screenshot functionality
- WiFi password extraction
- Discord token harvesting
- VPN and proxy detection
- File scanning capabilities

#### Export Formats
- Netscape cookies format (browser importable)
- JSON export (programmatic analysis)
- ZIP compression for data packaging
- Human-readable summary files

#### Configuration & Control
- .env-based configuration system
- RUN_ONCE mode (execute once and exit)
- SEND_TO_TELEGRAM toggle
- Module-level control flags
- Execution interval configuration

#### Documentation
- Comprehensive README with examples
- Technical implementation guide
- Cookie usage and import guide
- Browser extraction architecture document
- Installation and setup instructions
- Usage examples and scenarios
- Testing procedures

#### Code Quality
- Type hints throughout codebase
- Comprehensive error handling
- Modular architecture
- Clean separation of concerns
- Extensive inline documentation

### Fixed

- **Regex Pattern Issue**: v10/v11/v20 version support for AES-GCM
- **Cookie Column Issue**: Correctly reads `encrypted_value` instead of `value`
- **DPAPI Decryption**: Proper prefix handling for encrypted keys
- **SQLite Memoryview**: Automatic conversion of database BLOB types
- **Infinite Loop**: Removed auto-loop with RUN_ONCE configuration option

### Security

- Windows DPAPI integration for master key decryption
- AES-256-GCM encryption standard
- Safe credential handling
- Secure database access under lock conditions
- Clean error handling without information leakage

### Technical Specifications

- **Python Version**: 3.8+
- **Platform**: Windows 10/11
- **Encryption**: AES-256-GCM (v10, v11, v20)
- **Key Derivation**: Windows DPAPI
- **Database Format**: SQLite
- **Export Formats**: Netscape, JSON, ZIP

### Browser Compatibility

Tested and verified on:
- Google Chrome (v10, v11, v20 encryption)
- Microsoft Edge (Chromium-based)
- Brave Browser
- Opera
- Vivaldi

### Performance Metrics

- Per-browser extraction: 3-15 seconds
- Total multi-browser: ~30 seconds
- Data size: 20-150 KB per browser
- Database retry timeout: 5 attempts with exponential backoff

---

## Comparison with Real Infostealers

| Feature | Redline | Raccoon | Vidar | ShadowCollector v1.0 |
|---------|---------|---------|-------|----------------------|
| DPAPI Decryption | ✓ | ✓ | ✓ | ✓ |
| AES-256-GCM | ✓ | ✓ | ✓ | ✓ |
| Retry Logic | ✓ | Limited | ✓ | ✓ |
| Token Extraction | Limited | Limited | ✓ | ✓ |
| Domain Filtering | ✗ | ✗ | ✗ | ✓ |
| Multi-Profile | ✓ | ✓ | ✓ | ✓ |
| Clean Codebase | ✗ | ✗ | ✗ | ✓ |

---

## Future Roadmap (Phase 2+)

### Phase 2: Advanced Analysis
- IndexedDB token extraction
- Session storage analysis
- Cache storage investigation
- ServiceWorker registration data

### Phase 3: User Profiling
- History analysis and timeline
- Website categorization
- User behavior patterns
- Credential scoring system

### Phase 4: Extended Support
- Firefox NSS3 decryption
- Portable browser detection
- Advanced file searching
- System memory analysis

---

## Known Limitations

- Requires Windows platform
- Needs database access (handles with retries)
- Browser must be closed for direct database access
- Credit card extraction depends on browser storage format
- Some encrypted data may fail decryption if format changes

## Contributors

- Created as an educational security research project

## License

MIT License - See LICENSE file

---

**Version**: 1.0.0
**Status**: Stable
**Release Date**: May 21, 2026
