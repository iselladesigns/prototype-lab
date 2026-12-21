# iSella Digital Prototype Lab

Private repository for prototype development, review and deployment practice.

## Workflow

1. Create a feature branch.
2. Edit `docs/index.html`.
3. Run `python3 -m unittest discover -s tests -v`.
4. Open a pull request and review the checks.
5. Merge after review, then deploy to an approved staging host.

## Hosting

Keep client previews on an authenticated staging host. The optional cPanel example is in `examples/cpanel.yml.example`. GitHub Pages availability and visibility depend on your plan.

## Safety

Use synthetic data. Keep credentials out of Git. Record the deployed commit and previous release for rollback.
