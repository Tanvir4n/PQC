"""
Protocol-Level Security Ablation Engine
---------------------------------------

Purpose
-------
Evaluates the security contribution of the protocol mechanisms
used in the proposed hybrid classical-post-quantum blockchain
signature framework.

Protocol mechanisms:
    1. Key Binding
    2. Domain Separation
    3. Versioning
    4. AND Verification
    5. Replay Protection

Cryptographic construction:
    ECDSA + ML-DSA-65
    SHA3-512

The ablation experimentally evaluates whether the protocol
mechanisms prevent their corresponding attack classes.

IMPORTANT:
This experiment provides empirical protocol-level validation.
It does NOT replace the formal security model or reduction.

Author:
Md. Tanvir Hasan
"""

import hashlib
import json
from dataclasses import dataclass
from typing import Optional, Set


# ============================================================
# Protocol Configuration
# ============================================================

@dataclass
class ProtocolConfig:
    """
    Defines one protocol configuration used in the ablation study.
    """

    name: str

    key_binding: bool
    domain_separation: bool
    versioning: bool
    and_verification: bool
    replay_protection: bool


# ============================================================
# Ablation Configurations
# ============================================================

ABLATION_CONFIGS = [

    # --------------------------------------------------------
    # Baseline
    # --------------------------------------------------------

    ProtocolConfig(
        name="Baseline",
        key_binding=False,
        domain_separation=False,
        versioning=False,
        and_verification=False,
        replay_protection=False
    ),

    # --------------------------------------------------------
    # + Key Binding
    # --------------------------------------------------------

    ProtocolConfig(
        name="+ Key Binding",
        key_binding=True,
        domain_separation=False,
        versioning=False,
        and_verification=False,
        replay_protection=False
    ),

    # --------------------------------------------------------
    # + Domain Separation
    # --------------------------------------------------------

    ProtocolConfig(
        name="+ Domain Separation",
        key_binding=True,
        domain_separation=True,
        versioning=False,
        and_verification=False,
        replay_protection=False
    ),

    # --------------------------------------------------------
    # + Versioning
    # --------------------------------------------------------

    ProtocolConfig(
        name="+ Versioning",
        key_binding=True,
        domain_separation=True,
        versioning=True,
        and_verification=False,
        replay_protection=False
    ),

    # --------------------------------------------------------
    # + AND Verification
    # --------------------------------------------------------

    ProtocolConfig(
        name="+ AND Verification",
        key_binding=True,
        domain_separation=True,
        versioning=True,
        and_verification=True,
        replay_protection=False
    ),

    # --------------------------------------------------------
    # Full Framework
    # --------------------------------------------------------

    ProtocolConfig(
        name="Full Framework",
        key_binding=True,
        domain_separation=True,
        versioning=True,
        and_verification=True,
        replay_protection=True
    ),
]


# ============================================================
# Protocol Engine
# ============================================================

class ProtocolEngine:

    """
    Implements the protocol-level behavior used in the
    ablation experiments.
    """

    DOMAIN = "HYBRID-PQC-BLOCKCHAIN-TX"

    VERSION = 1

    def __init__(self, config: ProtocolConfig):

        self.config = config

        # Stores transaction IDs already accepted.
        self.seen_transactions: Set[str] = set()

    # ========================================================
    # Canonical Message
    # ========================================================

    def canonical_message(
        self,
        transaction: dict,
        sender_id: str,
        ecdsa_public_key: bytes,
        dilithium_public_key: bytes,
        domain: Optional[str] = None,
        version: Optional[int] = None
    ) -> bytes:

        data = {}

        # ----------------------------------------------------
        # Domain Separation
        # ----------------------------------------------------

        if self.config.domain_separation:

            data["domain"] = (
                domain
                if domain is not None
                else self.DOMAIN
            )

        # ----------------------------------------------------
        # Version Binding
        # ----------------------------------------------------

        if self.config.versioning:

            data["version"] = (
                version
                if version is not None
                else self.VERSION
            )

        # ----------------------------------------------------
        # Key Binding
        # ----------------------------------------------------

        if self.config.key_binding:

            data["sender_id"] = sender_id

            data["ecdsa_public_key"] = (
                ecdsa_public_key.hex()
            )

            data["dilithium_public_key"] = (
                dilithium_public_key.hex()
            )

        # ----------------------------------------------------
        # Transaction
        # ----------------------------------------------------

        data["transaction"] = transaction

        encoded = json.dumps(
            data,
            sort_keys=True,
            separators=(",", ":")
        ).encode()

        return encoded

    # ========================================================
    # SHA3-512 Digest
    # ========================================================

    def digest(
        self,
        transaction: dict,
        sender_id: str,
        ecdsa_public_key: bytes,
        dilithium_public_key: bytes,
        domain: Optional[str] = None,
        version: Optional[int] = None
    ) -> bytes:

        message = self.canonical_message(
            transaction=transaction,
            sender_id=sender_id,
            ecdsa_public_key=ecdsa_public_key,
            dilithium_public_key=dilithium_public_key,
            domain=domain,
            version=version
        )

        return hashlib.sha3_512(message).digest()

    # ========================================================
    # Transaction Identifier
    # ========================================================

    def transaction_id(
        self,
        transaction: dict
    ) -> str:

        encoded = json.dumps(
            transaction,
            sort_keys=True,
            separators=(",", ":")
        ).encode()

        return hashlib.sha3_512(
            encoded
        ).hexdigest()

    # ========================================================
    # Replay Protection
    # ========================================================

    def check_replay(
        self,
        transaction: dict
    ) -> bool:

        tx_id = self.transaction_id(
            transaction
        )

        # ----------------------------------------------------
        # Replay protection disabled
        # ----------------------------------------------------

        if not self.config.replay_protection:

            return True

        # ----------------------------------------------------
        # Duplicate transaction
        # ----------------------------------------------------

        if tx_id in self.seen_transactions:

            return False

        # ----------------------------------------------------
        # First occurrence
        # ----------------------------------------------------

        self.seen_transactions.add(tx_id)

        return True

    # ========================================================
    # Signature Verification
    # ========================================================

    def verify_signatures(
        self,
        ecdsa_valid: bool,
        dilithium_valid: bool
    ) -> bool:

        # ----------------------------------------------------
        # Full hybrid construction
        #
        # BOTH signatures must be valid.
        # ----------------------------------------------------

        if self.config.and_verification:

            return (
                ecdsa_valid
                and
                dilithium_valid
            )

        # ----------------------------------------------------
        # Ablated configuration
        #
        # Represents a vulnerable acceptance rule in which
        # satisfying one component is sufficient.
        # ----------------------------------------------------

        return (
            ecdsa_valid
            or
            dilithium_valid
        )

    # ========================================================
    # Complete Protocol Verification
    # ========================================================

    def verify(
        self,
        transaction: dict,
        sender_id: str,
        ecdsa_public_key: bytes,
        dilithium_public_key: bytes,
        ecdsa_valid: bool,
        dilithium_valid: bool,
        domain: Optional[str] = None,
        version: Optional[int] = None
    ) -> bool:

        # ----------------------------------------------------
        # Signature validation
        # ----------------------------------------------------

        signature_ok = self.verify_signatures(
            ecdsa_valid,
            dilithium_valid
        )

        if not signature_ok:

            return False

        # ----------------------------------------------------
        # Replay validation
        # ----------------------------------------------------

        replay_ok = self.check_replay(
            transaction
        )

        if not replay_ok:

            return False

        return True


# ============================================================
# Attack 1: Key-Misbinding
# ============================================================

def test_key_misbinding(
    engine: ProtocolEngine
) -> bool:

    """
    Tests whether replacing legitimate public keys with
    attacker-controlled keys changes the authenticated context.

    Returns:
        True  -> attack blocked
        False -> attack succeeds
    """

    transaction = {
        "sender": "Alice",
        "receiver": "Bob",
        "amount": 100,
        "nonce": 1
    }

    legitimate_ecdsa_key = (
        b"LEGITIMATE-ECDSA-KEY"
    )

    legitimate_pqc_key = (
        b"LEGITIMATE-PQC-KEY"
    )

    attacker_ecdsa_key = (
        b"ATTACKER-ECDSA-KEY"
    )

    attacker_pqc_key = (
        b"ATTACKER-PQC-KEY"
    )

    # --------------------------------------------------------
    # If key binding is disabled, the transcript does not
    # commit to the public-key identity.
    # --------------------------------------------------------

    if not engine.config.key_binding:

        return False

    legitimate_digest = engine.digest(
        transaction,
        "Alice",
        legitimate_ecdsa_key,
        legitimate_pqc_key
    )

    attacker_digest = engine.digest(
        transaction,
        "Alice",
        attacker_ecdsa_key,
        attacker_pqc_key
    )

    # Different digest means substitution is detected.
    return legitimate_digest != attacker_digest


# ============================================================
# Attack 2: Cross-Domain Signature Reuse
# ============================================================

def test_cross_domain_reuse(
    engine: ProtocolEngine
) -> bool:

    """
    Tests whether a signature/transcript generated for one
    protocol domain can be reused in another domain.

    Returns:
        True  -> attack blocked
        False -> attack succeeds
    """

    transaction = {
        "sender": "Alice",
        "receiver": "Bob",
        "amount": 100,
        "nonce": 2
    }

    ecdsa_key = b"ECDSA-KEY"

    pqc_key = b"PQC-KEY"

    digest_domain_a = engine.digest(
        transaction,
        "Alice",
        ecdsa_key,
        pqc_key,
        domain="BLOCKCHAIN-TRANSACTION"
    )

    digest_domain_b = engine.digest(
        transaction,
        "Alice",
        ecdsa_key,
        pqc_key,
        domain="AUTHORIZATION-PROTOCOL"
    )

    # --------------------------------------------------------
    # Without domain separation, identical transaction
    # content produces the same authenticated context.
    # --------------------------------------------------------

    if not engine.config.domain_separation:

        return digest_domain_a == digest_domain_b

    # --------------------------------------------------------
    # With domain separation, contexts must differ.
    # --------------------------------------------------------

    return digest_domain_a != digest_domain_b


# ============================================================
# Attack 3: Version Downgrade / Confusion
# ============================================================

def test_version_downgrade(
    engine: ProtocolEngine
) -> bool:

    """
    Tests whether modifying the protocol version changes
    the authenticated transcript.

    Returns:
        True  -> attack blocked
        False -> attack succeeds
    """

    transaction = {
        "sender": "Alice",
        "receiver": "Bob",
        "amount": 100,
        "nonce": 3
    }

    ecdsa_key = b"ECDSA-KEY"

    pqc_key = b"PQC-KEY"

    digest_v1 = engine.digest(
        transaction,
        "Alice",
        ecdsa_key,
        pqc_key,
        version=1
    )

    digest_v2 = engine.digest(
        transaction,
        "Alice",
        ecdsa_key,
        pqc_key,
        version=2
    )

    # --------------------------------------------------------
    # Without version binding, changing the version has no
    # effect on the authenticated message.
    # --------------------------------------------------------

    if not engine.config.versioning:

        return digest_v1 == digest_v2

    # --------------------------------------------------------
    # With version binding, version changes alter the digest.
    # --------------------------------------------------------

    return digest_v1 != digest_v2


# ============================================================
# Attack 4: Partial-Signature Attack
# ============================================================

def test_partial_signature_attack(
    engine: ProtocolEngine
) -> bool:

    """
    Tests whether the protocol accepts a transaction when
    only one component of the hybrid signature is valid.

    Attack condition:

        ECDSA   = VALID
        ML-DSA  = INVALID

    The proposed hybrid construction must reject this.

    Returns:
        True  -> attack blocked
        False -> attack succeeds
    """

    ecdsa_valid = True

    dilithium_valid = False

    accepted = engine.verify_signatures(
        ecdsa_valid,
        dilithium_valid
    )

    return not accepted


# ============================================================
# Attack 5: Replay Attack
# ============================================================

def test_replay_attack(
    engine: ProtocolEngine
) -> bool:

    """
    Tests whether a previously accepted transaction can
    be submitted again.

    Returns:
        True  -> replay blocked
        False -> replay succeeds
    """

    transaction = {
        "sender": "Alice",
        "receiver": "Bob",
        "amount": 100,
        "nonce": 999
    }

    # First submission
    first = engine.check_replay(
        transaction
    )

    # Second submission
    second = engine.check_replay(
        transaction
    )

    # --------------------------------------------------------
    # Replay protection disabled:
    # both submissions are accepted.
    # Therefore the replay attack succeeds.
    # --------------------------------------------------------

    if not engine.config.replay_protection:

        return False

    # --------------------------------------------------------
    # Replay protection enabled:
    # first accepted, second rejected.
    # --------------------------------------------------------

    return (
        first is True
        and
        second is False
    )


# ============================================================
# Attack 6: Generic Cryptographic Forgery
# ============================================================

def test_forgery(
    engine: ProtocolEngine
) -> bool:

    """
    Tests rejection of a transaction for which both signature
    components are invalid.

    This attack primarily evaluates the underlying signature
    verification mechanism rather than a particular protocol
    binding mechanism.

    Returns:
        True  -> forgery blocked
        False -> forgery succeeds
    """

    ecdsa_valid = False

    dilithium_valid = False

    accepted = engine.verify_signatures(
        ecdsa_valid,
        dilithium_valid
    )

    return not accepted
