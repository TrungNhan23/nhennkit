.PHONY: install dev clean build-deb

VERSION := 0.0.1
DEB_STAGING := dist/deb-staging
DEB_OUT := dist/nhennkit_$(VERSION)_all.deb

install dev:
	pip install -e .
	activate-global-python-argcomplete --user 2>/dev/null || true
	@echo ""
	@echo "Done. Restart your shell or run:  source ~/.bashrc"

build-nhenn:
	@rm -rf $(DEB_STAGING)
	@mkdir -p $(DEB_STAGING)/DEBIAN
	@mkdir -p $(DEB_STAGING)/etc/bash_completion.d
	register-python-argcomplete nhenn > $(DEB_STAGING)/etc/bash_completion.d/nhenn
	pip install --prefix=$(DEB_STAGING)/usr/local --no-deps .
	pip install -e . -q
	@cp debian/control $(DEB_STAGING)/DEBIAN/control
	@cp debian/postinst $(DEB_STAGING)/DEBIAN/postinst
	@cp debian/prerm $(DEB_STAGING)/DEBIAN/prerm
	@chmod 755 $(DEB_STAGING)/DEBIAN/postinst $(DEB_STAGING)/DEBIAN/prerm
	@mkdir -p dist
	dpkg-deb --build $(DEB_STAGING) $(DEB_OUT)
	@echo ""
	@echo "Built: $(DEB_OUT)"
	@echo "Install with: sudo dpkg -i $(DEB_OUT)"

clean:
	pip uninstall -y nhennkit 2>/dev/null || true
	find . -name "*.egg-info" -type d -exec rm -rf {} + 2>/dev/null || true
	rm -rf dist/
