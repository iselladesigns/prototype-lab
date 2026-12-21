# Standalone HTML hosting

The deployable folder is `docs/`. Keep `index.html` at its root and use relative paths such as `assets/styles.css` for additional files. Keep private source and secrets outside this folder.

## Choose a host

- GitHub Pages works for a public static preview. Configure Settings → Pages → Deploy from a branch → main → /docs. Verify the resulting URL and its visibility.
- For an agency sandbox on cPanel, use a dedicated SFTP account restricted to the intended preview directory. Confirm the domain document root and HTTPS certificate with the host. Protect confidential previews with host authentication.
- Prefer SFTP or a host-supported Git deployment. Avoid unencrypted FTP.

## SFTP setup

1. Obtain the host name, port, account name, exact remote directory and verified SSH host key fingerprint from the hosting provider.
2. Create a dedicated deployment key and restricted SFTP account. Install the public key on the host. Keep the private key in GitHub Actions secrets.
3. Create the remote preview directory and back up any existing content. Confirm the account cannot access production directories.
4. Copy `examples/sftp-deploy.yml.example` to `.github/workflows/sftp-deploy.yml` after reviewing the target. Configure the `staging` environment and secrets `SFTP_HOST`, `SFTP_USER`, `SFTP_REMOTE_DIR`, `SFTP_PRIVATE_KEY`, and `SFTP_KNOWN_HOSTS`. Optionally set the `SFTP_PORT` variable. Verify the known-hosts entry against the provider's fingerprint.
5. Run the workflow manually from main. It uploads the contents of `docs/`, including nested folders, to the existing remote directory. It skips dotfiles and leaves obsolete remote files in place.
6. Open the HTTPS URL and test the page and assets. Keep a copy of the previous release for rollback. Uploads can be partial if the connection fails.

The example has no active deployment trigger and no credentials. Do not commit keys or paste them into chat. For confidential or production content, add access controls, release backups and an appropriate approval process before deployment.
