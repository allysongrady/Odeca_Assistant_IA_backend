--
-- PostgreSQL database dump
--

\restrict b7bNII0gqQbmOYylBUs363ZwAEvR8A8G900wZArALtWqTyqm4Rd9DYHR3bbLRVi

-- Dumped from database version 14.24 (Ubuntu 14.24-0ubuntu0.22.04.1)
-- Dumped by pg_dump version 14.24 (Ubuntu 14.24-0ubuntu0.22.04.1)

-- Started on 2026-11-09 15:03:11 UTC

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- TOC entry 7 (class 2615 OID 69134)
-- Name: nyakiriza; Type: SCHEMA; Schema: -; Owner: postapp
--

CREATE SCHEMA nyakiriza;


ALTER SCHEMA nyakiriza OWNER TO postapp;

--
-- TOC entry 5201 (class 0 OID 0)
-- Dependencies: 7
-- Name: SCHEMA nyakiriza; Type: COMMENT; Schema: -; Owner: postapp
--

COMMENT ON SCHEMA nyakiriza IS 'Données d’acceptation des installations Starlink du projet NYAKIRIZA.';


--
-- TOC entry 2005 (class 1247 OID 69136)
-- Name: statut_fiche_code; Type: TYPE; Schema: nyakiriza; Owner: postapp
--

CREATE TYPE nyakiriza.statut_fiche_code AS ENUM (
    'brouillon',
    'soumise',
    'validee',
    'rejetee',
    'annulee'
);


ALTER TYPE nyakiriza.statut_fiche_code OWNER TO postapp;

--
-- TOC entry 2008 (class 1247 OID 69148)
-- Name: type_signataire_code; Type: TYPE; Schema: nyakiriza; Owner: postapp
--

CREATE TYPE nyakiriza.type_signataire_code AS ENUM (
    'representant_site',
    'installateur',
    'controleur'
);


ALTER TYPE nyakiriza.type_signataire_code OWNER TO postapp;

--
-- TOC entry 2011 (class 1247 OID 69156)
-- Name: type_site_code; Type: TYPE; Schema: nyakiriza; Owner: postapp
--

CREATE TYPE nyakiriza.type_site_code AS ENUM (
    'FOSA',
    'ECOFO',
    'AMD',
    'AUTRE'
);


ALTER TYPE nyakiriza.type_site_code OWNER TO postapp;

--
-- TOC entry 861 (class 1255 OID 69165)
-- Name: set_updated_at(); Type: FUNCTION; Schema: nyakiriza; Owner: postapp
--

CREATE FUNCTION nyakiriza.set_updated_at() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    NEW.updated_at := CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$;


ALTER FUNCTION nyakiriza.set_updated_at() OWNER TO postapp;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 817 (class 1259 OID 72090)
-- Name: affectations_agents; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.affectations_agents (
    id integer NOT NULL,
    agent_id integer NOT NULL,
    equipe_id integer NOT NULL,
    est_resp boolean DEFAULT false NOT NULL
);


ALTER TABLE nyakiriza.affectations_agents OWNER TO postapp;

--
-- TOC entry 816 (class 1259 OID 72089)
-- Name: affectations_agents_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.affectations_agents ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.affectations_agents_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 809 (class 1259 OID 72034)
-- Name: agents; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.agents (
    id integer NOT NULL,
    nom character varying(60) NOT NULL,
    prenom character varying(60) NOT NULL,
    email character varying(50) NOT NULL,
    telephone character varying(20) NOT NULL,
    adresse character varying(120),
    personne_urgence character varying(100),
    telephone_urgence character varying(20),
    fonction_id smallint NOT NULL,
    statut character varying(8) DEFAULT 'Actif'::character varying NOT NULL,
    date_naissance date,
    _uuid uuid,
    deviceid character varying(50),
    date_creation timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    date_modification timestamp without time zone,
    CONSTRAINT agents_statut_check CHECK (((statut)::text = ANY ((ARRAY['Actif'::character varying, 'Inactif'::character varying])::text[])))
);


ALTER TABLE nyakiriza.agents OWNER TO postapp;

--
-- TOC entry 813 (class 1259 OID 72062)
-- Name: agents_competences; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.agents_competences (
    id integer NOT NULL,
    agent_id integer NOT NULL,
    competence_id smallint NOT NULL
);


ALTER TABLE nyakiriza.agents_competences OWNER TO postapp;

--
-- TOC entry 812 (class 1259 OID 72061)
-- Name: agents_competences_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.agents_competences ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.agents_competences_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 808 (class 1259 OID 72033)
-- Name: agents_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.agents ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.agents_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 713 (class 1259 OID 69166)
-- Name: bailleur; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.bailleur (
    id integer NOT NULL,
    code character varying(200),
    nom character varying(200),
    type_bailleur_id integer,
    telephone character varying(50),
    email character varying(100),
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE nyakiriza.bailleur OWNER TO postapp;

--
-- TOC entry 714 (class 1259 OID 69173)
-- Name: bailleur_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

CREATE SEQUENCE nyakiriza.bailleur_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE nyakiriza.bailleur_id_seq OWNER TO postapp;

--
-- TOC entry 5202 (class 0 OID 0)
-- Dependencies: 714
-- Name: bailleur_id_seq; Type: SEQUENCE OWNED BY; Schema: nyakiriza; Owner: postapp
--

ALTER SEQUENCE nyakiriza.bailleur_id_seq OWNED BY nyakiriza.bailleur.id;


--
-- TOC entry 715 (class 1259 OID 69174)
-- Name: commande; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.commande (
    commande_id integer NOT NULL,
    reference character varying(100) NOT NULL,
    fournisseur_id integer NOT NULL,
    date_commande date NOT NULL,
    date_livraison_prevue date,
    statut_commande_id integer NOT NULL,
    piece_jointe character varying(255),
    observation text,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    type_equipement_id integer,
    quantite integer DEFAULT 0,
    utilisateur_id integer
);


ALTER TABLE nyakiriza.commande OWNER TO postapp;

--
-- TOC entry 716 (class 1259 OID 69182)
-- Name: commande_commande_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.commande ALTER COLUMN commande_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.commande_commande_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 717 (class 1259 OID 69183)
-- Name: commune; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.commune (
    commune_id bigint NOT NULL,
    district_id bigint NOT NULL,
    code_odk character varying(190) NOT NULL,
    nom character varying(180) NOT NULL,
    actif boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT ck_commune_nom CHECK ((btrim((nom)::text) <> ''::text))
);


ALTER TABLE nyakiriza.commune OWNER TO postapp;

--
-- TOC entry 718 (class 1259 OID 69190)
-- Name: commune_commune_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.commune ALTER COLUMN commune_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.commune_commune_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 811 (class 1259 OID 72054)
-- Name: competences; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.competences (
    id smallint NOT NULL,
    nom character varying(25) NOT NULL,
    descr character varying(60)
);


ALTER TABLE nyakiriza.competences OWNER TO postapp;

--
-- TOC entry 810 (class 1259 OID 72053)
-- Name: competences_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.competences ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.competences_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 719 (class 1259 OID 69191)
-- Name: controle_catalogue; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.controle_catalogue (
    controle_id bigint NOT NULL,
    code_odk character varying(100) NOT NULL,
    code_section character varying(100) NOT NULL,
    libelle_section character varying(180) NOT NULL,
    libelle_controle text NOT NULL,
    ordre_affichage smallint NOT NULL,
    actif boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT ck_controle_libelle CHECK ((btrim(libelle_controle) <> ''::text))
);


ALTER TABLE nyakiriza.controle_catalogue OWNER TO postapp;

--
-- TOC entry 720 (class 1259 OID 69199)
-- Name: controle_catalogue_controle_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.controle_catalogue ALTER COLUMN controle_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.controle_catalogue_controle_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 721 (class 1259 OID 69200)
-- Name: controle_reponse; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.controle_reponse (
    reponse_id bigint NOT NULL,
    fiche_id bigint NOT NULL,
    controle_id bigint NOT NULL,
    resultat character varying(10) NOT NULL,
    observation text,
    action_corrective text,
    corrige boolean DEFAULT false NOT NULL,
    corrige_at timestamp with time zone,
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT ck_correction_date CHECK (((NOT corrige) OR (corrige_at IS NOT NULL))),
    CONSTRAINT ck_non_conformite_detail CHECK ((((resultat)::text <> 'nc'::text) OR (length(btrim(COALESCE(observation, action_corrective, ''::text))) >= 5)))
);


ALTER TABLE nyakiriza.controle_reponse OWNER TO postapp;

--
-- TOC entry 5203 (class 0 OID 0)
-- Dependencies: 721
-- Name: TABLE controle_reponse; Type: COMMENT; Schema: nyakiriza; Owner: postapp
--

COMMENT ON TABLE nyakiriza.controle_reponse IS 'Réponses Conforme / Non conforme / Non applicable aux 32 contrôles.';


--
-- TOC entry 722 (class 1259 OID 69210)
-- Name: controle_reponse_reponse_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.controle_reponse ALTER COLUMN reponse_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.controle_reponse_reponse_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 723 (class 1259 OID 69211)
-- Name: devises; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.devises (
    id integer NOT NULL,
    description character varying(50)
);


ALTER TABLE nyakiriza.devises OWNER TO postapp;

--
-- TOC entry 724 (class 1259 OID 69214)
-- Name: devises_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.devises ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.devises_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 725 (class 1259 OID 69215)
-- Name: district; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.district (
    district_id bigint NOT NULL,
    province_id bigint NOT NULL,
    code_odk character varying(160) NOT NULL,
    nom character varying(180) NOT NULL,
    type_district character varying(30),
    actif boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT ck_district_nom CHECK ((btrim((nom)::text) <> ''::text))
);


ALTER TABLE nyakiriza.district OWNER TO postapp;

--
-- TOC entry 726 (class 1259 OID 69222)
-- Name: district_district_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.district ALTER COLUMN district_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.district_district_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 823 (class 1259 OID 72530)
-- Name: district_sanitaire; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.district_sanitaire (
    id bigint NOT NULL,
    description character varying
);


ALTER TABLE nyakiriza.district_sanitaire OWNER TO postapp;

--
-- TOC entry 822 (class 1259 OID 72529)
-- Name: district_sanitaire_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.district_sanitaire ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME nyakiriza.district_sanitaire_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 819 (class 1259 OID 72110)
-- Name: enrolements_agents; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.enrolements_agents (
    id integer NOT NULL,
    _uuid uuid NOT NULL,
    telephone_saisi character varying(20) NOT NULL,
    device_id character varying(100),
    date_enrolement timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL
);


ALTER TABLE nyakiriza.enrolements_agents OWNER TO postapp;

--
-- TOC entry 818 (class 1259 OID 72109)
-- Name: enrolements_agents_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.enrolements_agents ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.enrolements_agents_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 727 (class 1259 OID 69223)
-- Name: entrepots; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.entrepots (
    entrepot_id integer NOT NULL,
    nom character varying(150) NOT NULL,
    province_id integer,
    commune_id integer,
    zone_id integer,
    colline_id integer,
    adresse text,
    latitude numeric(10,7),
    longitude numeric(10,7),
    responsable integer,
    telephone character varying(30),
    email character varying(150),
    statut boolean DEFAULT true,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE nyakiriza.entrepots OWNER TO postapp;

--
-- TOC entry 728 (class 1259 OID 69230)
-- Name: entrepots_entrepot_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

CREATE SEQUENCE nyakiriza.entrepots_entrepot_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE nyakiriza.entrepots_entrepot_id_seq OWNER TO postapp;

--
-- TOC entry 5204 (class 0 OID 0)
-- Dependencies: 728
-- Name: entrepots_entrepot_id_seq; Type: SEQUENCE OWNED BY; Schema: nyakiriza; Owner: postapp
--

ALTER SEQUENCE nyakiriza.entrepots_entrepot_id_seq OWNED BY nyakiriza.entrepots.entrepot_id;


--
-- TOC entry 729 (class 1259 OID 69231)
-- Name: equipements; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.equipements (
    id integer NOT NULL,
    type_equipement_id integer NOT NULL,
    numero_serie character varying(100),
    device_id character varying(100),
    numero_kit character varying(50),
    ligne_service character varying(100),
    statut_id integer DEFAULT 1 NOT NULL,
    entrepot_id integer,
    projet_id integer,
    date_fin_garantie date,
    date_creation timestamp with time zone DEFAULT now() NOT NULL,
    date_modification timestamp with time zone DEFAULT now() NOT NULL,
    categorie_kit_id integer
);


ALTER TABLE nyakiriza.equipements OWNER TO postapp;

--
-- TOC entry 730 (class 1259 OID 69237)
-- Name: equipements_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

CREATE SEQUENCE nyakiriza.equipements_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE nyakiriza.equipements_id_seq OWNER TO postapp;

--
-- TOC entry 5205 (class 0 OID 0)
-- Dependencies: 730
-- Name: equipements_id_seq; Type: SEQUENCE OWNED BY; Schema: nyakiriza; Owner: postapp
--

ALTER SEQUENCE nyakiriza.equipements_id_seq OWNED BY nyakiriza.equipements.id;


--
-- TOC entry 815 (class 1259 OID 72080)
-- Name: equipes; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.equipes (
    id integer NOT NULL,
    nom_equipe character varying(60) NOT NULL,
    target smallint DEFAULT 0 NOT NULL,
    CONSTRAINT equipes_target_check CHECK ((target >= 0))
);


ALTER TABLE nyakiriza.equipes OWNER TO postapp;

--
-- TOC entry 814 (class 1259 OID 72079)
-- Name: equipes_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.equipes ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.equipes_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 731 (class 1259 OID 69238)
-- Name: fiche_acceptation; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.fiche_acceptation (
    fiche_id bigint NOT NULL,
    installation_id bigint NOT NULL,
    id_collecte_odk uuid NOT NULL,
    version_formulaire character varying(30) DEFAULT '2026091506'::character varying NOT NULL,
    date_collecte date DEFAULT CURRENT_DATE NOT NULL,
    debut_collecte timestamp with time zone,
    fin_collecte timestamp with time zone,
    appareil character varying(255),
    latitude_collectee numeric(9,6) NOT NULL,
    longitude_collectee numeric(9,6) NOT NULL,
    altitude_m numeric(8,2),
    precision_gps_m numeric(8,2),
    statut nyakiriza.statut_fiche_code DEFAULT 'brouillon'::nyakiriza.statut_fiche_code NOT NULL,
    decision_acceptation character varying(30),
    reserves text,
    modifications_apporter text,
    date_limite_correction date,
    nom_representant_site character varying(180),
    fonction_representant_site character varying(180),
    nom_controleur character varying(180),
    soumis_at timestamp with time zone,
    valide_at timestamp with time zone,
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT ck_collecte_latitude CHECK (((latitude_collectee >= ('-90'::integer)::numeric) AND (latitude_collectee <= (90)::numeric))),
    CONSTRAINT ck_collecte_longitude CHECK (((longitude_collectee >= ('-180'::integer)::numeric) AND (longitude_collectee <= (180)::numeric))),
    CONSTRAINT ck_collecte_periode CHECK (((fin_collecte IS NULL) OR (debut_collecte IS NULL) OR (fin_collecte >= debut_collecte))),
    CONSTRAINT ck_decision_reserves CHECK (((decision_acceptation IS NULL) OR ((decision_acceptation)::text = 'acceptee'::text) OR ((btrim(COALESCE(reserves, ''::text)) <> ''::text) AND (date_limite_correction IS NOT NULL)))),
    CONSTRAINT ck_precision_gps CHECK (((precision_gps_m IS NULL) OR (precision_gps_m >= (0)::numeric)))
);


ALTER TABLE nyakiriza.fiche_acceptation OWNER TO postapp;

--
-- TOC entry 5206 (class 0 OID 0)
-- Dependencies: 731
-- Name: TABLE fiche_acceptation; Type: COMMENT; Schema: nyakiriza; Owner: postapp
--

COMMENT ON TABLE nyakiriza.fiche_acceptation IS 'En-tête d’une collecte ODK d’acceptation d’installation.';


--
-- TOC entry 732 (class 1259 OID 69253)
-- Name: fiche_acceptation_fiche_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.fiche_acceptation ALTER COLUMN fiche_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.fiche_acceptation_fiche_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 733 (class 1259 OID 69254)
-- Name: fiche_installateur; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.fiche_installateur (
    fiche_installateur_id bigint NOT NULL,
    fiche_id bigint NOT NULL,
    installateur_id bigint NOT NULL,
    nom_autre character varying(180),
    entreprise_autre character varying(180),
    est_principal boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT ck_installateur_autre CHECK (((nom_autre IS NULL) OR (btrim((nom_autre)::text) <> ''::text)))
);


ALTER TABLE nyakiriza.fiche_installateur OWNER TO postapp;

--
-- TOC entry 734 (class 1259 OID 69260)
-- Name: fiche_installateur_fiche_installateur_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.fiche_installateur ALTER COLUMN fiche_installateur_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.fiche_installateur_fiche_installateur_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 807 (class 1259 OID 72026)
-- Name: fonctions; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.fonctions (
    id smallint NOT NULL,
    nom character varying(15) NOT NULL
);


ALTER TABLE nyakiriza.fonctions OWNER TO postapp;

--
-- TOC entry 806 (class 1259 OID 72025)
-- Name: fonctions_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.fonctions ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.fonctions_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 735 (class 1259 OID 69261)
-- Name: fournisseur; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.fournisseur (
    id bigint NOT NULL,
    raison_sociale character varying(200) NOT NULL,
    nom_commercial character varying(200),
    personne_contact character varying(150),
    fonction_contact character varying(100),
    telephone character varying(30),
    email character varying(150),
    site_web character varying(200),
    pays_id integer,
    ville character varying(100),
    adresse text,
    numero_rc character varying(100),
    numero_nif character varying(100),
    mode_paiement character varying(100),
    devise_id integer,
    actif boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE nyakiriza.fournisseur OWNER TO postapp;

--
-- TOC entry 736 (class 1259 OID 69268)
-- Name: fournisseur_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

CREATE SEQUENCE nyakiriza.fournisseur_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE nyakiriza.fournisseur_id_seq OWNER TO postapp;

--
-- TOC entry 5207 (class 0 OID 0)
-- Dependencies: 736
-- Name: fournisseur_id_seq; Type: SEQUENCE OWNED BY; Schema: nyakiriza; Owner: postapp
--

ALTER SEQUENCE nyakiriza.fournisseur_id_seq OWNED BY nyakiriza.fournisseur.id;


--
-- TOC entry 737 (class 1259 OID 69269)
-- Name: installateur; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.installateur (
    installateur_id bigint NOT NULL,
    code_odk character varying(100),
    nom_complet character varying(180) NOT NULL,
    entreprise character varying(180),
    telephone character varying(30),
    email character varying(254),
    est_option_autre boolean DEFAULT false NOT NULL,
    actif boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT ck_installateur_nom CHECK ((btrim((nom_complet)::text) <> ''::text))
);


ALTER TABLE nyakiriza.installateur OWNER TO postapp;

--
-- TOC entry 738 (class 1259 OID 69279)
-- Name: installateur_installateur_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.installateur ALTER COLUMN installateur_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.installateur_installateur_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 739 (class 1259 OID 69280)
-- Name: installation; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.installation (
    installation_id bigint NOT NULL,
    site_reference_id bigint NOT NULL,
    date_installation date NOT NULL,
    numero_kit character varying(50) NOT NULL,
    numero_serie_antenne character varying(100) NOT NULL,
    numero_serie_routeur character varying(100) NOT NULL,
    numero_serie_qos character varying(100) NOT NULL,
    ssid_wifi character varying(100) NOT NULL,
    emplacement_community text,
    longueur_ethernet_m numeric(6,2),
    actif boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT ck_installation_date CHECK ((date_installation <= CURRENT_DATE)),
    CONSTRAINT ck_longueur_ethernet CHECK (((longueur_ethernet_m IS NULL) OR ((longueur_ethernet_m > (0)::numeric) AND (longueur_ethernet_m < (100)::numeric)))),
    CONSTRAINT ck_numero_kit CHECK (((numero_kit)::text ~ '^[A-Za-z0-9-]{5,50}$'::text)),
    CONSTRAINT ck_serie_antenne CHECK ((length(btrim((numero_serie_antenne)::text)) >= 5)),
    CONSTRAINT ck_serie_qos CHECK ((length(btrim((numero_serie_qos)::text)) >= 5)),
    CONSTRAINT ck_serie_routeur CHECK ((length(btrim((numero_serie_routeur)::text)) >= 5))
);


ALTER TABLE nyakiriza.installation OWNER TO postapp;

--
-- TOC entry 740 (class 1259 OID 69294)
-- Name: installation_installation_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.installation ALTER COLUMN installation_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.installation_installation_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 741 (class 1259 OID 69295)
-- Name: installation_kit_starlink_json; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.installation_kit_starlink_json (
    id_json bigint NOT NULL,
    data_json text,
    traite smallint DEFAULT 0,
    date_insertion timestamp without time zone
);


ALTER TABLE nyakiriza.installation_kit_starlink_json OWNER TO postapp;

--
-- TOC entry 742 (class 1259 OID 69301)
-- Name: installation_kit_starlink_json_id_json_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.installation_kit_starlink_json ALTER COLUMN id_json ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME nyakiriza.installation_kit_starlink_json_id_json_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 743 (class 1259 OID 69302)
-- Name: journal_audit; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.journal_audit (
    audit_id bigint NOT NULL,
    fiche_id bigint,
    entite character varying(100) NOT NULL,
    entite_id character varying(100) NOT NULL,
    action character varying(30) NOT NULL,
    ancienne_valeur jsonb,
    nouvelle_valeur jsonb,
    auteur character varying(180),
    appareil character varying(255),
    adresse_ip inet,
    effectue_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT ck_audit_action CHECK (((action)::text = ANY (ARRAY[('INSERT'::character varying)::text, ('UPDATE'::character varying)::text, ('DELETE'::character varying)::text, ('VALIDATION'::character varying)::text, ('REJET'::character varying)::text, ('SYNCHRONISATION'::character varying)::text])))
);


ALTER TABLE nyakiriza.journal_audit OWNER TO postapp;

--
-- TOC entry 744 (class 1259 OID 69309)
-- Name: journal_audit_audit_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.journal_audit ALTER COLUMN audit_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.journal_audit_audit_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 745 (class 1259 OID 69310)
-- Name: logistique_chauffeur; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.logistique_chauffeur (
    chauffeur_id integer NOT NULL,
    nom character varying(100) NOT NULL,
    telephone character varying(30),
    email character varying(100),
    adresse character varying(100),
    numero_permis character varying(50),
    categorie_permis character varying(20),
    actif boolean DEFAULT true,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE nyakiriza.logistique_chauffeur OWNER TO postapp;

--
-- TOC entry 746 (class 1259 OID 69315)
-- Name: logistique_chauffeur_chauffeur_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.logistique_chauffeur ALTER COLUMN chauffeur_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.logistique_chauffeur_chauffeur_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 747 (class 1259 OID 69316)
-- Name: logistique_vehicule; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.logistique_vehicule (
    vehicule_id integer NOT NULL,
    plaque character varying(30) NOT NULL,
    marque character varying(50),
    modele character varying(50),
    consommation_l100 numeric(5,2),
    actif boolean DEFAULT true,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE nyakiriza.logistique_vehicule OWNER TO postapp;

--
-- TOC entry 748 (class 1259 OID 69321)
-- Name: logistique_vehicule_vehicule_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.logistique_vehicule ALTER COLUMN vehicule_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.logistique_vehicule_vehicule_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 749 (class 1259 OID 69322)
-- Name: mesure_fonctionnement; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.mesure_fonctionnement (
    fiche_id bigint NOT NULL,
    debit_descendant_mbps numeric(10,2) NOT NULL,
    debit_montant_mbps numeric(10,2) NOT NULL,
    latence_ms integer NOT NULL,
    consommation_actuelle integer NOT NULL,
    quota_abonnement integer NOT NULL,
    nombre_personnes_formees integer NOT NULL,
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT ck_consommation CHECK ((consommation_actuelle >= 0)),
    CONSTRAINT ck_debit_descendant CHECK (((debit_descendant_mbps >= (0)::numeric) AND (debit_descendant_mbps <= (10000)::numeric))),
    CONSTRAINT ck_debit_montant CHECK (((debit_montant_mbps >= (0)::numeric) AND (debit_montant_mbps <= (10000)::numeric))),
    CONSTRAINT ck_latence CHECK (((latence_ms >= 0) AND (latence_ms <= 10000))),
    CONSTRAINT ck_personnes_formees CHECK ((nombre_personnes_formees >= 1)),
    CONSTRAINT ck_quota CHECK ((quota_abonnement > 0))
);


ALTER TABLE nyakiriza.mesure_fonctionnement OWNER TO postapp;

--
-- TOC entry 750 (class 1259 OID 69333)
-- Name: mission_equipements_transportes; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.mission_equipements_transportes (
    mission_equipement_id integer NOT NULL,
    mission_logistique_id integer NOT NULL,
    type_equipement_id integer NOT NULL,
    kit_number character varying(100),
    quantite integer NOT NULL
);


ALTER TABLE nyakiriza.mission_equipements_transportes OWNER TO postapp;

--
-- TOC entry 751 (class 1259 OID 69336)
-- Name: mission_equipements_transportes_mission_equipement_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.mission_equipements_transportes ALTER COLUMN mission_equipement_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.mission_equipements_transportes_mission_equipement_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 752 (class 1259 OID 69337)
-- Name: mission_logistique; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.mission_logistique (
    mission_logistique_id integer NOT NULL,
    vehicule_id integer NOT NULL,
    chauffeur_id integer NOT NULL,
    kilometrage_depart integer,
    kilometrage_retour integer,
    distance_prevue_km integer,
    consommation_l100 numeric(5,2),
    litres_autorises numeric(8,2),
    date_depart timestamp without time zone,
    date_retour timestamp without time zone,
    observation text,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE nyakiriza.mission_logistique OWNER TO postapp;

--
-- TOC entry 753 (class 1259 OID 69343)
-- Name: mission_logistique_mission_logistique_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.mission_logistique ALTER COLUMN mission_logistique_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.mission_logistique_mission_logistique_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 754 (class 1259 OID 69344)
-- Name: mouvement_stock; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.mouvement_stock (
    mouvement_stock_id integer NOT NULL,
    type_equipement_id integer NOT NULL,
    commande_id integer,
    type_mouvement_id integer NOT NULL,
    stock_avant integer,
    quantite_ajoute integer,
    stock_apres integer,
    date_mouvement timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    utilisateur_id integer,
    observation text
);


ALTER TABLE nyakiriza.mouvement_stock OWNER TO postapp;

--
-- TOC entry 755 (class 1259 OID 69350)
-- Name: mouvement_stock_mouvement_stock_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.mouvement_stock ALTER COLUMN mouvement_stock_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.mouvement_stock_mouvement_stock_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 756 (class 1259 OID 69351)
-- Name: photo_acceptation; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.photo_acceptation (
    photo_id bigint NOT NULL,
    fiche_id bigint NOT NULL,
    photo_type_id bigint NOT NULL,
    uri_fichier text NOT NULL,
    nom_fichier character varying(255),
    mime_type character varying(100) DEFAULT 'image/jpeg'::character varying NOT NULL,
    taille_octets bigint,
    empreinte_sha256 character(64),
    prise_at timestamp with time zone,
    latitude numeric(9,6),
    longitude numeric(9,6),
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT ck_photo_latitude CHECK (((latitude IS NULL) OR ((latitude >= ('-90'::integer)::numeric) AND (latitude <= (90)::numeric)))),
    CONSTRAINT ck_photo_longitude CHECK (((longitude IS NULL) OR ((longitude >= ('-180'::integer)::numeric) AND (longitude <= (180)::numeric)))),
    CONSTRAINT ck_photo_sha256 CHECK (((empreinte_sha256 IS NULL) OR (empreinte_sha256 ~ '^[0-9a-fA-F]{64}$'::text))),
    CONSTRAINT ck_photo_taille CHECK (((taille_octets IS NULL) OR (taille_octets > 0))),
    CONSTRAINT ck_photo_uri CHECK ((btrim(uri_fichier) <> ''::text))
);


ALTER TABLE nyakiriza.photo_acceptation OWNER TO postapp;

--
-- TOC entry 5208 (class 0 OID 0)
-- Dependencies: 756
-- Name: TABLE photo_acceptation; Type: COMMENT; Schema: nyakiriza; Owner: postapp
--

COMMENT ON TABLE nyakiriza.photo_acceptation IS 'Métadonnées des 43 photos techniques ; les fichiers sont conservés hors base.';


--
-- TOC entry 757 (class 1259 OID 69363)
-- Name: photo_acceptation_photo_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.photo_acceptation ALTER COLUMN photo_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.photo_acceptation_photo_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 758 (class 1259 OID 69364)
-- Name: photo_catalogue; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.photo_catalogue (
    photo_type_id bigint NOT NULL,
    code_odk character varying(100) NOT NULL,
    code_section character varying(100) NOT NULL,
    libelle_section character varying(180) NOT NULL,
    libelle_photo character varying(180) NOT NULL,
    description text NOT NULL,
    obligatoire boolean DEFAULT true NOT NULL,
    ordre_affichage smallint NOT NULL,
    actif boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL
);


ALTER TABLE nyakiriza.photo_catalogue OWNER TO postapp;

--
-- TOC entry 759 (class 1259 OID 69372)
-- Name: photo_catalogue_photo_type_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.photo_catalogue ALTER COLUMN photo_type_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.photo_catalogue_photo_type_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 760 (class 1259 OID 69373)
-- Name: project; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.project (
    id integer NOT NULL,
    client_id integer,
    bailleur_id integer,
    code character varying(200) NOT NULL,
    name character varying(200) NOT NULL,
    description text,
    statut_id integer,
    start_date date,
    end_date date,
    target_sites integer DEFAULT 0 NOT NULL,
    target_starlink_kits integer DEFAULT 0 NOT NULL,
    target_qos_routers integer DEFAULT 0 NOT NULL,
    budget_amount numeric(18,2),
    budget_currency integer DEFAULT 1 NOT NULL,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL
);


ALTER TABLE nyakiriza.project OWNER TO postapp;

--
-- TOC entry 761 (class 1259 OID 69384)
-- Name: project_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

CREATE SEQUENCE nyakiriza.project_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE nyakiriza.project_id_seq OWNER TO postapp;

--
-- TOC entry 5209 (class 0 OID 0)
-- Dependencies: 761
-- Name: project_id_seq; Type: SEQUENCE OWNED BY; Schema: nyakiriza; Owner: postapp
--

ALTER SEQUENCE nyakiriza.project_id_seq OWNED BY nyakiriza.project.id;


--
-- TOC entry 762 (class 1259 OID 69385)
-- Name: province; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.province (
    province_id bigint NOT NULL,
    code_odk character varying(120) NOT NULL,
    nom character varying(150) NOT NULL,
    actif boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT ck_province_nom CHECK ((btrim((nom)::text) <> ''::text))
);


ALTER TABLE nyakiriza.province OWNER TO postapp;

--
-- TOC entry 763 (class 1259 OID 69392)
-- Name: province_province_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.province ALTER COLUMN province_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.province_province_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 764 (class 1259 OID 69393)
-- Name: ref_conformite; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.ref_conformite (
    code character varying(10) NOT NULL,
    libelle character varying(100) NOT NULL,
    ordre_affichage smallint NOT NULL,
    actif boolean DEFAULT true NOT NULL,
    CONSTRAINT ck_ref_conformite_code CHECK ((btrim((code)::text) <> ''::text))
);


ALTER TABLE nyakiriza.ref_conformite OWNER TO postapp;

--
-- TOC entry 765 (class 1259 OID 69398)
-- Name: ref_decision_acceptation; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.ref_decision_acceptation (
    code character varying(30) NOT NULL,
    libelle character varying(150) NOT NULL,
    ordre_affichage smallint NOT NULL,
    actif boolean DEFAULT true NOT NULL,
    CONSTRAINT ck_ref_decision_code CHECK ((btrim((code)::text) <> ''::text))
);


ALTER TABLE nyakiriza.ref_decision_acceptation OWNER TO postapp;

--
-- TOC entry 766 (class 1259 OID 69403)
-- Name: signature_acceptation; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.signature_acceptation (
    signature_id bigint NOT NULL,
    fiche_id bigint NOT NULL,
    signature_type_id bigint NOT NULL,
    uri_fichier text NOT NULL,
    empreinte_sha256 character(64),
    signe_par character varying(180) NOT NULL,
    signe_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT ck_signature_nom CHECK ((btrim((signe_par)::text) <> ''::text)),
    CONSTRAINT ck_signature_sha256 CHECK (((empreinte_sha256 IS NULL) OR (empreinte_sha256 ~ '^[0-9a-fA-F]{64}$'::text))),
    CONSTRAINT ck_signature_uri CHECK ((btrim(uri_fichier) <> ''::text))
);


ALTER TABLE nyakiriza.signature_acceptation OWNER TO postapp;

--
-- TOC entry 5210 (class 0 OID 0)
-- Dependencies: 766
-- Name: TABLE signature_acceptation; Type: COMMENT; Schema: nyakiriza; Owner: postapp
--

COMMENT ON TABLE nyakiriza.signature_acceptation IS 'Métadonnées et URI des 3 signatures de validation.';


--
-- TOC entry 767 (class 1259 OID 69413)
-- Name: signature_acceptation_signature_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.signature_acceptation ALTER COLUMN signature_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.signature_acceptation_signature_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 768 (class 1259 OID 69414)
-- Name: signature_catalogue; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.signature_catalogue (
    signature_type_id bigint NOT NULL,
    code_odk character varying(100) NOT NULL,
    libelle character varying(180) NOT NULL,
    ordre_affichage smallint NOT NULL,
    actif boolean DEFAULT true NOT NULL
);


ALTER TABLE nyakiriza.signature_catalogue OWNER TO postapp;

--
-- TOC entry 769 (class 1259 OID 69418)
-- Name: signature_catalogue_signature_type_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.signature_catalogue ALTER COLUMN signature_type_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.signature_catalogue_signature_type_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 770 (class 1259 OID 69419)
-- Name: site; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.site (
    site_id bigint NOT NULL,
    commune_id bigint NOT NULL,
    code_odk character varying(230) NOT NULL,
    nom character varying(250) NOT NULL,
    type_site nyakiriza.type_site_code NOT NULL,
    latitude_ref numeric(9,6),
    longitude_ref numeric(9,6),
    actif boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT ck_site_latitude CHECK (((latitude_ref IS NULL) OR ((latitude_ref >= ('-90'::integer)::numeric) AND (latitude_ref <= (90)::numeric)))),
    CONSTRAINT ck_site_longitude CHECK (((longitude_ref IS NULL) OR ((longitude_ref >= ('-180'::integer)::numeric) AND (longitude_ref <= (180)::numeric)))),
    CONSTRAINT ck_site_nom CHECK ((btrim((nom)::text) <> ''::text))
);


ALTER TABLE nyakiriza.site OWNER TO postapp;

--
-- TOC entry 771 (class 1259 OID 69428)
-- Name: site_reference; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.site_reference (
    site_reference_id bigint NOT NULL,
    site_id bigint NOT NULL,
    code_odk character varying(250) NOT NULL,
    nom_reference character varying(250) NOT NULL,
    phase character varying(50),
    entreprise character varying(120),
    lot character varying(30),
    option_reference character varying(30),
    actif boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT ck_reference_nom CHECK ((btrim((nom_reference)::text) <> ''::text))
);


ALTER TABLE nyakiriza.site_reference OWNER TO postapp;

--
-- TOC entry 772 (class 1259 OID 69437)
-- Name: site_reference_site_reference_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.site_reference ALTER COLUMN site_reference_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.site_reference_site_reference_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 773 (class 1259 OID 69438)
-- Name: site_site_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.site ALTER COLUMN site_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.site_site_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 774 (class 1259 OID 69439)
-- Name: site_status; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.site_status (
    id integer NOT NULL,
    description text NOT NULL
);


ALTER TABLE nyakiriza.site_status OWNER TO postapp;

--
-- TOC entry 775 (class 1259 OID 69444)
-- Name: site_status_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

CREATE SEQUENCE nyakiriza.site_status_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE nyakiriza.site_status_id_seq OWNER TO postapp;

--
-- TOC entry 5211 (class 0 OID 0)
-- Dependencies: 775
-- Name: site_status_id_seq; Type: SEQUENCE OWNED BY; Schema: nyakiriza; Owner: postapp
--

ALTER SEQUENCE nyakiriza.site_status_id_seq OWNED BY nyakiriza.site_status.id;


--
-- TOC entry 776 (class 1259 OID 69445)
-- Name: site_type; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.site_type (
    id integer NOT NULL,
    description text NOT NULL
);


ALTER TABLE nyakiriza.site_type OWNER TO postapp;

--
-- TOC entry 777 (class 1259 OID 69450)
-- Name: site_type_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

CREATE SEQUENCE nyakiriza.site_type_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE nyakiriza.site_type_id_seq OWNER TO postapp;

--
-- TOC entry 5212 (class 0 OID 0)
-- Dependencies: 777
-- Name: site_type_id_seq; Type: SEQUENCE OWNED BY; Schema: nyakiriza; Owner: postapp
--

ALTER SEQUENCE nyakiriza.site_type_id_seq OWNED BY nyakiriza.site_type.id;


--
-- TOC entry 778 (class 1259 OID 69451)
-- Name: sites; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.sites (
    id integer NOT NULL,
    project_id integer NOT NULL,
    code_site character varying(100) NOT NULL,
    nom_site character varying(255) NOT NULL,
    type_site_id integer NOT NULL,
    province_id integer,
    commune_id integer,
    zone_id integer,
    colline_id integer,
    latitude numeric(10,7),
    longitude numeric(10,7),
    source_energie_id integer,
    responsable_site character varying(255),
    responsable_tel character varying(50),
    nombre_utilisateurs_estimes integer DEFAULT 0,
    statut_id integer DEFAULT 1 NOT NULL,
    date_creation timestamp with time zone DEFAULT now() NOT NULL,
    date_modification timestamp with time zone DEFAULT now() NOT NULL,
    installation_id integer,
    phase character varying,
    entreprise character varying,
    lot character varying,
    option character varying,
    district_sanitaire_id integer,
    nom_centre_sante character varying,
    district_sanitaire integer
);


ALTER TABLE nyakiriza.sites OWNER TO postapp;

--
-- TOC entry 779 (class 1259 OID 69460)
-- Name: sites_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

CREATE SEQUENCE nyakiriza.sites_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE nyakiriza.sites_id_seq OWNER TO postapp;

--
-- TOC entry 5213 (class 0 OID 0)
-- Dependencies: 779
-- Name: sites_id_seq; Type: SEQUENCE OWNED BY; Schema: nyakiriza; Owner: postapp
--

ALTER SEQUENCE nyakiriza.sites_id_seq OWNED BY nyakiriza.sites.id;


--
-- TOC entry 780 (class 1259 OID 69461)
-- Name: source_energie; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.source_energie (
    id integer NOT NULL,
    description text NOT NULL
);


ALTER TABLE nyakiriza.source_energie OWNER TO postapp;

--
-- TOC entry 781 (class 1259 OID 69466)
-- Name: source_energie_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

CREATE SEQUENCE nyakiriza.source_energie_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE nyakiriza.source_energie_id_seq OWNER TO postapp;

--
-- TOC entry 5214 (class 0 OID 0)
-- Dependencies: 781
-- Name: source_energie_id_seq; Type: SEQUENCE OWNED BY; Schema: nyakiriza; Owner: postapp
--

ALTER SEQUENCE nyakiriza.source_energie_id_seq OWNED BY nyakiriza.source_energie.id;


--
-- TOC entry 782 (class 1259 OID 69467)
-- Name: statut_commande; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.statut_commande (
    statut_commande_id integer NOT NULL,
    description character varying(100) NOT NULL
);


ALTER TABLE nyakiriza.statut_commande OWNER TO postapp;

--
-- TOC entry 783 (class 1259 OID 69470)
-- Name: statut_commande_statut_commande_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.statut_commande ALTER COLUMN statut_commande_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.statut_commande_statut_commande_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 784 (class 1259 OID 69471)
-- Name: statut_equipement; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.statut_equipement (
    id integer NOT NULL,
    libelle character varying(100) NOT NULL
);


ALTER TABLE nyakiriza.statut_equipement OWNER TO postapp;

--
-- TOC entry 785 (class 1259 OID 69474)
-- Name: statut_equipement_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

CREATE SEQUENCE nyakiriza.statut_equipement_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE nyakiriza.statut_equipement_id_seq OWNER TO postapp;

--
-- TOC entry 5215 (class 0 OID 0)
-- Dependencies: 785
-- Name: statut_equipement_id_seq; Type: SEQUENCE OWNED BY; Schema: nyakiriza; Owner: postapp
--

ALTER SEQUENCE nyakiriza.statut_equipement_id_seq OWNED BY nyakiriza.statut_equipement.id;


--
-- TOC entry 786 (class 1259 OID 69475)
-- Name: statut_projet; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.statut_projet (
    id integer NOT NULL,
    description text NOT NULL
);


ALTER TABLE nyakiriza.statut_projet OWNER TO postapp;

--
-- TOC entry 787 (class 1259 OID 69480)
-- Name: statut_projet_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

CREATE SEQUENCE nyakiriza.statut_projet_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE nyakiriza.statut_projet_id_seq OWNER TO postapp;

--
-- TOC entry 5216 (class 0 OID 0)
-- Dependencies: 787
-- Name: statut_projet_id_seq; Type: SEQUENCE OWNED BY; Schema: nyakiriza; Owner: postapp
--

ALTER SEQUENCE nyakiriza.statut_projet_id_seq OWNED BY nyakiriza.statut_projet.id;


--
-- TOC entry 788 (class 1259 OID 69481)
-- Name: stock; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.stock (
    stock_id integer NOT NULL,
    type_equipement_id integer NOT NULL,
    quantite integer DEFAULT 0 NOT NULL,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE nyakiriza.stock OWNER TO postapp;

--
-- TOC entry 789 (class 1259 OID 69486)
-- Name: stock_stock_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.stock ALTER COLUMN stock_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.stock_stock_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 790 (class 1259 OID 69487)
-- Name: synchronisation_odk; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.synchronisation_odk (
    synchronisation_id bigint NOT NULL,
    fiche_id bigint,
    instance_id_odk character varying(255) NOT NULL,
    submission_id character varying(255),
    formulaire_id character varying(180) NOT NULL,
    version_formulaire character varying(30) NOT NULL,
    donnees_brutes jsonb NOT NULL,
    recu_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    traite_at timestamp with time zone,
    erreur_traitement text,
    CONSTRAINT ck_odk_json_objet CHECK ((jsonb_typeof(donnees_brutes) = 'object'::text))
);


ALTER TABLE nyakiriza.synchronisation_odk OWNER TO postapp;

--
-- TOC entry 5217 (class 0 OID 0)
-- Dependencies: 790
-- Name: TABLE synchronisation_odk; Type: COMMENT; Schema: nyakiriza; Owner: postapp
--

COMMENT ON TABLE nyakiriza.synchronisation_odk IS 'Charge utile ODK brute conservée pour traçabilité et retraitement.';


--
-- TOC entry 791 (class 1259 OID 69494)
-- Name: synchronisation_odk_synchronisation_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE nyakiriza.synchronisation_odk ALTER COLUMN synchronisation_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME nyakiriza.synchronisation_odk_synchronisation_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 792 (class 1259 OID 69495)
-- Name: type_bailleur; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.type_bailleur (
    id integer NOT NULL,
    code character varying(200),
    name character varying(200)
);


ALTER TABLE nyakiriza.type_bailleur OWNER TO postapp;

--
-- TOC entry 793 (class 1259 OID 69498)
-- Name: type_bailleur_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

CREATE SEQUENCE nyakiriza.type_bailleur_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE nyakiriza.type_bailleur_id_seq OWNER TO postapp;

--
-- TOC entry 5218 (class 0 OID 0)
-- Dependencies: 793
-- Name: type_bailleur_id_seq; Type: SEQUENCE OWNED BY; Schema: nyakiriza; Owner: postapp
--

ALTER SEQUENCE nyakiriza.type_bailleur_id_seq OWNED BY nyakiriza.type_bailleur.id;


--
-- TOC entry 794 (class 1259 OID 69499)
-- Name: type_equipement; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.type_equipement (
    id integer NOT NULL,
    code character varying(50) NOT NULL,
    description character varying(100) NOT NULL
);


ALTER TABLE nyakiriza.type_equipement OWNER TO postapp;

--
-- TOC entry 795 (class 1259 OID 69502)
-- Name: type_equipement_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

CREATE SEQUENCE nyakiriza.type_equipement_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE nyakiriza.type_equipement_id_seq OWNER TO postapp;

--
-- TOC entry 5219 (class 0 OID 0)
-- Dependencies: 795
-- Name: type_equipement_id_seq; Type: SEQUENCE OWNED BY; Schema: nyakiriza; Owner: postapp
--

ALTER SEQUENCE nyakiriza.type_equipement_id_seq OWNED BY nyakiriza.type_equipement.id;


--
-- TOC entry 796 (class 1259 OID 69503)
-- Name: type_mouvement; Type: TABLE; Schema: nyakiriza; Owner: postapp
--

CREATE TABLE nyakiriza.type_mouvement (
    id integer NOT NULL,
    libelle character varying(100) NOT NULL,
    description text,
    code character varying(50)
);


ALTER TABLE nyakiriza.type_mouvement OWNER TO postapp;

--
-- TOC entry 797 (class 1259 OID 69508)
-- Name: type_mouvement_id_seq; Type: SEQUENCE; Schema: nyakiriza; Owner: postapp
--

CREATE SEQUENCE nyakiriza.type_mouvement_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE nyakiriza.type_mouvement_id_seq OWNER TO postapp;

--
-- TOC entry 5220 (class 0 OID 0)
-- Dependencies: 797
-- Name: type_mouvement_id_seq; Type: SEQUENCE OWNED BY; Schema: nyakiriza; Owner: postapp
--

ALTER SEQUENCE nyakiriza.type_mouvement_id_seq OWNED BY nyakiriza.type_mouvement.id;


--
-- TOC entry 798 (class 1259 OID 69509)
-- Name: v_completude_fiche; Type: VIEW; Schema: nyakiriza; Owner: postapp
--

CREATE VIEW nyakiriza.v_completude_fiche AS
 SELECT f.fiche_id,
    ( SELECT count(*) AS count
           FROM nyakiriza.controle_catalogue
          WHERE controle_catalogue.actif) AS controles_attendus,
    count(DISTINCT cr.controle_id) AS controles_renseignes,
    ( SELECT count(*) AS count
           FROM nyakiriza.photo_catalogue
          WHERE (photo_catalogue.actif AND photo_catalogue.obligatoire)) AS photos_obligatoires,
    count(DISTINCT pa.photo_type_id) FILTER (WHERE pc.obligatoire) AS photos_obligatoires_recues,
    ( SELECT count(*) AS count
           FROM nyakiriza.signature_catalogue
          WHERE signature_catalogue.actif) AS signatures_attendues,
    count(DISTINCT sa.signature_type_id) AS signatures_recues
   FROM ((((nyakiriza.fiche_acceptation f
     LEFT JOIN nyakiriza.controle_reponse cr ON ((cr.fiche_id = f.fiche_id)))
     LEFT JOIN nyakiriza.photo_acceptation pa ON ((pa.fiche_id = f.fiche_id)))
     LEFT JOIN nyakiriza.photo_catalogue pc ON ((pc.photo_type_id = pa.photo_type_id)))
     LEFT JOIN nyakiriza.signature_acceptation sa ON ((sa.fiche_id = f.fiche_id)))
  GROUP BY f.fiche_id;


ALTER TABLE nyakiriza.v_completude_fiche OWNER TO postapp;

--
-- TOC entry 799 (class 1259 OID 69514)
-- Name: v_fiche_resume; Type: VIEW; Schema: nyakiriza; Owner: postapp
--

CREATE VIEW nyakiriza.v_fiche_resume AS
SELECT
    NULL::bigint AS fiche_id,
    NULL::uuid AS id_collecte_odk,
    NULL::date AS date_collecte,
    NULL::character varying(150) AS province,
    NULL::character varying(180) AS district,
    NULL::character varying(180) AS commune,
    NULL::character varying(250) AS site,
    NULL::character varying(250) AS nom_reference,
    NULL::character varying(50) AS numero_kit,
    NULL::nyakiriza.statut_fiche_code AS statut,
    NULL::character varying(30) AS decision_acceptation,
    NULL::bigint AS nombre_non_conformites,
    NULL::bigint AS nombre_photos_collectees;


ALTER TABLE nyakiriza.v_fiche_resume OWNER TO postapp;

--
-- TOC entry 4547 (class 2604 OID 69518)
-- Name: bailleur id; Type: DEFAULT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.bailleur ALTER COLUMN id SET DEFAULT nextval('nyakiriza.bailleur_id_seq'::regclass);


--
-- TOC entry 4569 (class 2604 OID 69519)
-- Name: entrepots entrepot_id; Type: DEFAULT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.entrepots ALTER COLUMN entrepot_id SET DEFAULT nextval('nyakiriza.entrepots_entrepot_id_seq'::regclass);


--
-- TOC entry 4572 (class 2604 OID 69520)
-- Name: equipements id; Type: DEFAULT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.equipements ALTER COLUMN id SET DEFAULT nextval('nyakiriza.equipements_id_seq'::regclass);


--
-- TOC entry 4589 (class 2604 OID 69521)
-- Name: fournisseur id; Type: DEFAULT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.fournisseur ALTER COLUMN id SET DEFAULT nextval('nyakiriza.fournisseur_id_seq'::regclass);


--
-- TOC entry 4639 (class 2604 OID 69522)
-- Name: project id; Type: DEFAULT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.project ALTER COLUMN id SET DEFAULT nextval('nyakiriza.project_id_seq'::regclass);


--
-- TOC entry 4664 (class 2604 OID 69523)
-- Name: site_status id; Type: DEFAULT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.site_status ALTER COLUMN id SET DEFAULT nextval('nyakiriza.site_status_id_seq'::regclass);


--
-- TOC entry 4665 (class 2604 OID 69524)
-- Name: site_type id; Type: DEFAULT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.site_type ALTER COLUMN id SET DEFAULT nextval('nyakiriza.site_type_id_seq'::regclass);


--
-- TOC entry 4666 (class 2604 OID 69525)
-- Name: sites id; Type: DEFAULT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.sites ALTER COLUMN id SET DEFAULT nextval('nyakiriza.sites_id_seq'::regclass);


--
-- TOC entry 4671 (class 2604 OID 69526)
-- Name: source_energie id; Type: DEFAULT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.source_energie ALTER COLUMN id SET DEFAULT nextval('nyakiriza.source_energie_id_seq'::regclass);


--
-- TOC entry 4672 (class 2604 OID 69527)
-- Name: statut_equipement id; Type: DEFAULT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.statut_equipement ALTER COLUMN id SET DEFAULT nextval('nyakiriza.statut_equipement_id_seq'::regclass);


--
-- TOC entry 4673 (class 2604 OID 69528)
-- Name: statut_projet id; Type: DEFAULT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.statut_projet ALTER COLUMN id SET DEFAULT nextval('nyakiriza.statut_projet_id_seq'::regclass);


--
-- TOC entry 4678 (class 2604 OID 69529)
-- Name: type_bailleur id; Type: DEFAULT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.type_bailleur ALTER COLUMN id SET DEFAULT nextval('nyakiriza.type_bailleur_id_seq'::regclass);


--
-- TOC entry 4679 (class 2604 OID 69530)
-- Name: type_equipement id; Type: DEFAULT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.type_equipement ALTER COLUMN id SET DEFAULT nextval('nyakiriza.type_equipement_id_seq'::regclass);


--
-- TOC entry 4680 (class 2604 OID 69531)
-- Name: type_mouvement id; Type: DEFAULT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.type_mouvement ALTER COLUMN id SET DEFAULT nextval('nyakiriza.type_mouvement_id_seq'::regclass);


--
-- TOC entry 5191 (class 0 OID 72090)
-- Dependencies: 817
-- Data for Name: affectations_agents; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.affectations_agents (id, agent_id, equipe_id, est_resp) FROM stdin;
\.


--
-- TOC entry 5183 (class 0 OID 72034)
-- Dependencies: 809
-- Data for Name: agents; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.agents (id, nom, prenom, email, telephone, adresse, personne_urgence, telephone_urgence, fonction_id, statut, date_naissance, _uuid, deviceid, date_creation, date_modification) FROM stdin;
\.


--
-- TOC entry 5187 (class 0 OID 72062)
-- Dependencies: 813
-- Data for Name: agents_competences; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.agents_competences (id, agent_id, competence_id) FROM stdin;
\.


--
-- TOC entry 5095 (class 0 OID 69166)
-- Dependencies: 713
-- Data for Name: bailleur; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.bailleur (id, code, nom, type_bailleur_id, telephone, email, created_at, updated_at) FROM stdin;
1	BAI001	BRB	\N	+25768685800	erickssonishaka@gmail.com	2026-07-09 14:47:58.345146	2026-07-09 14:47:58.345155
2	45r	ertrttre	\N	\N	\N	2026-07-17 09:58:36.405545	2026-07-17 09:58:36.405561
3	AA001	OBUHA	\N	HHHHHHHHHHHHHHHHHH	nina@gmail.com	2026-07-29 09:17:29.212672	2026-07-29 09:17:29.212689
\.


--
-- TOC entry 5097 (class 0 OID 69174)
-- Dependencies: 715
-- Data for Name: commande; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.commande (commande_id, reference, fournisseur_id, date_commande, date_livraison_prevue, statut_commande_id, piece_jointe, observation, created_at, updated_at, type_equipement_id, quantite, utilisateur_id) FROM stdin;
2	CMD-002	1	2026-07-15	2026-07-23	1	commande/piece_jointe/INSTALLATION_KIT_2.xlsx	ok	2026-07-17 10:41:50.045646	2026-07-17 10:41:50.045664	2	50	\N
3	CMD-ROUTEUR_QOS-20260720-003	1	2026-07-20	2026-07-20	1	commande/piece_jointe/July_1_-_Dhanyashri.pdf	test	2026-07-21 10:59:21.981621	2026-07-21 10:59:21.981645	2	20	\N
4	CMD-CBL-20260721-004	1	2026-07-21	2026-07-23	1	commande/piece_jointe/34999985c764e8120cd3b25a839729cc.webp	test cable	2026-07-22 10:06:57.422304	2026-07-22 10:06:57.422312	4	20	\N
5	CMD-KIT-20260726-005	4	2026-07-26	2026-07-25	1	commande/piece_jointe/PARTIE_V.docx	TEST	2026-07-27 13:59:40.739813	2026-07-27 13:59:40.739827	1	100	\N
6	CMD-2-20260729-006	4	2026-07-29	2026-07-30	1	commande/piece_jointe/clients_starlink_2026-07-16.xlsx	TEST	2026-07-31 10:10:04.258116	2026-07-31 10:34:19.372887	9	100	\N
8	CMD-KIT-20260824-008	1	2026-08-24	2026-08-27	2		test	2026-08-25 10:33:09.734182	2026-08-26 18:15:46.734963	1	45	39
9	CMD-MAT-20260826-009	4	2026-08-26	2026-08-27	3		test  test	2026-08-27 15:23:41.928852	2026-08-27 15:23:41.928868	5	20	39
10	CMD-SWT-20260825-010	4	2026-08-25	2026-08-26	4	commande/piece_jointe/SPECIFICATION_FONCTIONNELLE.docx	test	2026-08-27 15:29:26.999555	2026-08-27 15:32:50.129063	3	40	39
7	CMD-KIT-20260824-007	4	2026-08-24	2026-08-30	3	commande/piece_jointe/Screenshot_2025-02-20_093940.png	soumis	2026-08-25 10:12:00.244369	2026-08-27 16:10:41.311399	1	25	39
11	CMD-CBL-20260826-011	1	2026-08-26	2026-08-26	3	commande/piece_jointe/SPECIFICATION_FONCTIONNELLE_gFvmP39.docx	test	2026-08-27 17:11:39.808	2026-08-27 17:11:39.808014	4	20	39
12	CMD-KIT-20260826-012	1	2026-08-26	2026-08-26	3		test	2026-08-27 17:25:31.234925	2026-08-27 17:25:31.234938	1	30	39
1	CMD-001	4	2026-07-08	2026-07-09	4	commande/piece_jointe/July_1_-_Jenna_Khana.pdf	test	2026-07-09 17:06:49.29428	2026-08-27 17:27:22.96393	1	190	\N
13	CMD-KIT-20260827-013	1	2026-08-27	2026-08-28	3	commande/piece_jointe/SPECIFICATION_FONCTIONNELLE_S9yIYzO.docx	test	2026-08-28 15:08:07.292746	2026-08-28 15:08:07.292761	1	45	39
14	CMD-KIT-20260827-014	5	2026-08-27	2026-08-29	4	commande/piece_jointe/Grid_and_Cluster_Groupe6_UGL.pdf	test	2026-08-28 15:16:26.522657	2026-08-28 15:20:22.680813	1	20	39
15	CMD-KIT-20260827-015	5	2026-08-27	2026-08-28	3	commande/piece_jointe/ordre_mission_poste_112_2.pdf	test	2026-08-28 15:21:20.74953	2026-08-28 15:21:20.749541	1	40	39
16	CMD-CBL-20260827-016	5	2026-08-27	2026-08-30	3	commande/piece_jointe/ordre_mission_poste_110.pdf	test  test dev	2026-08-28 15:24:51.460105	2026-08-28 15:24:51.460118	4	20	39
\.


--
-- TOC entry 5099 (class 0 OID 69183)
-- Dependencies: 717
-- Data for Name: commune; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.commune (commune_id, district_id, code_odk, nom, actif, created_at, updated_at) FROM stdin;
1	6	c_bubanza_bds_bubanza_bubanza_e4345f	BUBANZA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
2	6	c_bubanza_bds_bubanza_musigati_cff685	MUSIGATI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
3	5	c_bubanza_bds_mpanda_gihanga_5e6eac	GIHANGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
4	5	c_bubanza_bds_mpanda_mpanda_ee1650	MPANDA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
5	5	c_bubanza_bds_mpanda_rugazi_4aa0d1	RUGAZI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
6	4	c_bubanza_bubanza_bubanza_de738b	BUBANZA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
7	3	c_bubanza_gihanga_gihanga_788a0f	GIHANGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
8	2	c_bubanza_musigati_musigati_ef276b	MUSIGATI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
9	1	c_bubanza_rugazi_rugazi_85a0f3	RUGAZI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
10	9	c_bujumbura_bds_isare_isare_ea5070	ISARE	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
11	9	c_bujumbura_bds_isare_mubimbi_9f8ad8	MUBIMBI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
12	9	c_bujumbura_bds_isare_mutimbuzi_c251d9	MUTIMBUZI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
13	8	c_bujumbura_bds_kabezi_kabezi_b08e75	KABEZI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
14	8	c_bujumbura_bds_kabezi_mutambu_e0f3ae	MUTAMBU	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
15	7	c_bujumbura_bds_rwibaga_mugongo_manga_49e5c0	MUGONGO-MANGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
16	7	c_bujumbura_bds_rwibaga_nyabiraba_23b751	NYABIRABA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
17	12	c_bururi_bds_bururi_bururi_788e48	BURURI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
18	12	c_bururi_bds_bururi_vyanda_376796	VYANDA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
19	11	c_bururi_bds_matana_matana_b6305c	MATANA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
20	11	c_bururi_bds_matana_mugamaba_fddd49	MUGAMABA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
21	10	c_bururi_bds_rutovu_rutovu_376ed2	RUTOVU	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
22	10	c_bururi_bds_rutovu_songa_fe540d	SONGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
23	14	c_cankuzo_bds_cankuzo_cankuzo_0664bf	CANKUZO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
24	14	c_cankuzo_bds_cankuzo_cendajuru_09b434	CENDAJURU	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
25	14	c_cankuzo_bds_cankuzo_kigamba_983349	KIGAMBA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
26	13	c_cankuzo_bds_murore_gisagara_5757f4	GISAGARA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
27	13	c_cankuzo_bds_murore_mishiha_4ef488	MISHIHA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
28	18	c_cibitoke_bds_bukinanyana_bukinanyana_9ba675	BUKINANYANA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
29	18	c_cibitoke_bds_bukinanyana_murwi_eedcf5	MURWI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
30	17	c_cibitoke_bds_mabayi_mabayi_a58952	MABAYI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
31	17	c_cibitoke_bds_mabayi_mugina_8ed273	MUGINA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
32	16	c_cibitoke_buganda_buganda_f726d1	BUGANDA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
33	15	c_cibitoke_bukinanyana_bukinanyana_4fb5b9	BUKINANYANA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
34	25	c_gitega_bds_gitega_gasorwe_9d258c	GASORWE	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
35	25	c_gitega_bds_gitega_giheta_a1cf68	GIHETA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
36	25	c_gitega_bds_gitega_gitega_98208f	GITEGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
37	25	c_gitega_bds_gitega_giteranyi_85ff32	GITERANYI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
38	24	c_gitega_bds_kibuye_bukirasazi_fdbd46	BUKIRASAZI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
39	24	c_gitega_bds_kibuye_buraza_df7415	BURAZA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
40	24	c_gitega_bds_kibuye_itaba_73758b	ITABA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
41	24	c_gitega_bds_kibuye_makebuko_5f1e31	MAKEBUKO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
42	23	c_gitega_bds_mutaho_bugendana_d858e7	BUGENDANA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
43	23	c_gitega_bds_mutaho_mutaho_a79192	MUTAHO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
44	22	c_gitega_bds_ryasoro_gishubi_ca8632	GISHUBI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
45	22	c_gitega_bds_ryasoro_nyarusange_963c96	NYARUSANGE	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
46	22	c_gitega_bds_ryasoro_ryansoro_5ced04	RYANSORO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
47	21	c_gitega_bugendana_bugendana_70c49e	BUGENDANA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
48	20	c_gitega_nyarusange_nyarusange_ca9a99	NYARUSANGE	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
49	19	c_gitega_ryansoro_ryansoro_ba3aaf	RYANSORO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
50	27	c_karuzi_bds_buhiga_bugenyuzi_a7e634	BUGENYUZI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
51	27	c_karuzi_bds_buhiga_buhiga_899f5f	BUHIGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
52	27	c_karuzi_bds_buhiga_gitaramuka_de6f61	GITARAMUKA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
53	26	c_karuzi_bds_nyabikere_gihogazi_9994d5	GIHOGAZI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
54	26	c_karuzi_bds_nyabikere_mutumba_5707de	MUTUMBA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
55	26	c_karuzi_bds_nyabikere_nyabikere_17cab2	NYABIKERE	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
56	26	c_karuzi_bds_nyabikere_shombo_ebd46d	SHOMBO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
57	30	c_kayanza_bds_gahombo_gahombo_297af1	GAHOMBO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
58	30	c_kayanza_bds_gahombo_gatara_e46489	GATARA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
59	29	c_kayanza_bds_kayanza_gashoho_2962eb	GASHOHO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
60	29	c_kayanza_bds_kayanza_kabarore_fce8ad	KABARORE	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
61	28	c_kayanza_bds_musema_giteranyi_df1614	GITERANYI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
62	28	c_kayanza_bds_musema_matongo_2ea700	MATONGO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
63	28	c_kayanza_bds_musema_rango_68a35f	RANGO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
64	31	c_kirundo_ntega_ntega_2ba1a1	NTEGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
65	33	c_makamba_bds_makamba_kayogoro_c86910	KAYOGORO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
66	33	c_makamba_bds_makamba_kibago_99ea38	KIBAGO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
67	33	c_makamba_bds_makamba_makamba_145802	MAKAMBA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
68	32	c_makamba_bds_nyanza_lac_mabanda_b44c95	MABANDA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
69	32	c_makamba_bds_nyanza_lac_nyanza_lac_b3ea5c	NYANZA-LAC	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
70	32	c_makamba_bds_nyanza_lac_vugizo_27d770	VUGIZO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
71	42	c_muyinga_bds_gashoho_gashoho_aaa96c	GASHOHO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
72	42	c_muyinga_bds_gashoho_gasorwe_ef17c1	GASORWE	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
73	41	c_muyinga_bds_giteranyi_butihinda_c791e0	BUTIHINDA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
74	41	c_muyinga_bds_giteranyi_giteranyi_8b8f03	GITERANYI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
75	40	c_muyinga_bds_muyinga_buhinyuza_a8a1e3	BUHINYUZA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
76	40	c_muyinga_bds_muyinga_muyinga_6273e5	MUYINGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
77	40	c_muyinga_bds_muyinga_mwakiro_fdeca1	MWAKIRO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
78	39	c_muyinga_buhinyuza_buhinyuza_ec6614	BUHINYUZA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
79	38	c_muyinga_gashoho_gashoho_651cc5	GASHOHO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
80	38	c_muyinga_gashoho_gasorwe_62a883	GASORWE	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
81	38	c_muyinga_gashoho_muyinga_5c7836	MUYINGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
82	37	c_muyinga_gasorwe_muyinga_f712bc	MUYINGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
83	37	c_muyinga_gasorwe_mwakiro_725b8c	MWAKIRO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
84	36	c_muyinga_giteranyi_giteranyi_54f4ff	GITERANYI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
85	36	c_muyinga_giteranyi_mwakiro_e58320	MWAKIRO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
86	35	c_muyinga_muyinga_muyinga_25b07e	MUYINGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
87	34	c_muyinga_mwakiro_mwakiro_e553af	MWAKIRO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
88	44	c_mwaro_bds_fota_gisozi_b82e28	GISOZI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
89	44	c_mwaro_bds_fota_ndava_9fe665	NDAVA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
90	44	c_mwaro_bds_fota_rusaka_e5b4b0	RUSAKA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
91	43	c_mwaro_bds_kibumbu_bisoro_df2aa4	BISORO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
92	43	c_mwaro_bds_kibumbu_kayokwe_f39599	KAYOKWE	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
93	43	c_mwaro_bds_kibumbu_nyabihanga_5bd6c1	NYABIHANGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
94	49	c_ngozi_bds_buye_gashikanwa_f10d1b	GASHIKANWA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
95	49	c_ngozi_bds_buye_mwumba_b18062	MWUMBA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
96	49	c_ngozi_bds_buye_nyamurenza_3bf1cc	NYAMURENZA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
97	48	c_ngozi_bds_kiremba_kiremba_524eb2	KIREMBA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
98	48	c_ngozi_bds_kiremba_marangara_b71658	MARANGARA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
99	48	c_ngozi_bds_kiremba_tangara_5ea1f3	TANGARA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
100	47	c_ngozi_bds_ngozi_busiga_d20de8	BUSIGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
101	47	c_ngozi_bds_ngozi_ngozi_8a3006	NGOZI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
102	47	c_ngozi_bds_ngozi_ruhororo_018b4f	RUHORORO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
103	46	c_ngozi_gashikanwa_gashikanwa_a5d70c	GASHIKANWA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
104	45	c_ngozi_ruhororo_ruhororo_55bf3b	RUHORORO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
105	51	c_rumonge_bds_bugarama_bugarama_48ffdc	BUGARAMA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
106	51	c_rumonge_bds_bugarama_burambi_11a0ff	BURAMBI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
107	51	c_rumonge_bds_bugarama_muhuta_22c2d6	MUHUTA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
108	50	c_rumonge_bds_rumonge_buyengero_711c13	BUYENGERO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
109	50	c_rumonge_bds_rumonge_rumonge_8bc02e	RUMONGE	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
110	53	c_rutana_bds_gihofi_bukemba_9c40d8	BUKEMBA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
111	53	c_rutana_bds_gihofi_giharo_db5e09	GIHARO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
112	53	c_rutana_bds_gihofi_gitanga_a32d04	GITANGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
113	52	c_rutana_bds_rutana_musongati_70d4d7	MUSONGATI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
114	52	c_rutana_bds_rutana_rutana_cd510f	RUTANA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
115	57	c_ruyigi_bds_butezi_butaganzwa_7c5767	BUTAGANZWA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
116	57	c_ruyigi_bds_butezi_muyinga_e392d7	MUYINGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
117	57	c_ruyigi_bds_butezi_mwakiro_998809	MWAKIRO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
118	56	c_ruyigi_bds_gisuru_gisuru_88a96c	GISURU	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
119	56	c_ruyigi_bds_gisuru_mwakiro_b5fe3d	MWAKIRO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
120	55	c_ruyigi_bds_kinyinya_kinyinya_54ed61	KINYINYA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
121	55	c_ruyigi_bds_kinyinya_nyabitsinda_42d6c8	NYABITSINDA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
122	54	c_ruyigi_bds_ruyigi_bweru_0b2002	BWERU	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
123	54	c_ruyigi_bds_ruyigi_ruyigi_526571	RUYIGI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
\.


--
-- TOC entry 5185 (class 0 OID 72054)
-- Dependencies: 811
-- Data for Name: competences; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.competences (id, nom, descr) FROM stdin;
1	Pose	Installation equipements
2	Cablage	Cablage installations
3	Config reseau	Configuration reseau
4	Electricite PV	Installation solaire
\.


--
-- TOC entry 5101 (class 0 OID 69191)
-- Dependencies: 719
-- Data for Name: controle_catalogue; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.controle_catalogue (controle_id, code_odk, code_section, libelle_section, libelle_controle, ordre_affichage, actif, created_at) FROM stdin;
1	ant_batiment_pv	antenne	2. ANTENNE	L’antenne est située sur le bâtiment où est installée l’installation PV	1	t	2026-09-29 14:53:30.422991+00
2	ant_zone_degagee	antenne	2. ANTENNE	L’antenne est située dans une zone dégagée (pas d’arbre, ni toiture, ni poteau électrique)	2	t	2026-09-29 14:53:30.422991+00
3	ant_fixation	antenne	2. ANTENNE	Antenne fixée au mur avec son support	3	t	2026-09-29 14:53:30.422991+00
4	ant_ombre_pv	antenne	2. ANTENNE	L’antenne ne fait pas d’ombre sur l’installation PV	4	t	2026-09-29 14:53:30.422991+00
5	ant_boulons	antenne	2. ANTENNE	Boulons serrés correctement	5	t	2026-09-29 14:53:30.422991+00
6	ant_orientation	antenne	2. ANTENNE	Orientation correcte	6	t	2026-09-29 14:53:30.422991+00
7	ant_terre	antenne	2. ANTENNE	Mât de fixation raccordé à la terre (câble vert/jaune - 6 mm²)	7	t	2026-09-29 14:53:30.422991+00
8	cab_origine	cables	3. CÂBLES	Câbles utilisés fournis par Starlink	8	t	2026-09-29 14:53:30.422991+00
9	cab_colliers_uv	cables	3. CÂBLES	Câbles fixés avec des colliers résistants aux UV	9	t	2026-09-29 14:53:30.422991+00
10	cab_protection	cables	3. CÂBLES	Passage des câbles évitant les angles vifs, zones de piétinement et sources de chaleur	10	t	2026-09-29 14:53:30.422991+00
11	cab_proprete	cables	3. CÂBLES	Passage des câbles « propre » : fixés aux murs / plafond	11	t	2026-09-29 14:53:30.422991+00
12	cab_goutte_eau	cables	3. CÂBLES	Passage de câble en « goutte d’eau » avant l’entrée dans le bâtiment pour éviter les infiltrations d’eau	12	t	2026-09-29 14:53:30.422991+00
13	cab_etancheite	cables	3. CÂBLES	Traversée de mur/toiture étanche (presse-étoupe ou passe-câble avec joint silicone)	13	t	2026-09-29 14:53:30.422991+00
14	rsl_local	routeur_starlink	4. ROUTEUR STARLINK	Routeur Starlink installé dans le local technique PV	14	t	2026-09-29 14:53:30.422991+00
15	rsl_abri	routeur_starlink	4. ROUTEUR STARLINK	Routeur installé à l’abri du soleil	15	t	2026-09-29 14:53:30.422991+00
16	rsl_connexion	routeur_starlink	4. ROUTEUR STARLINK	Routeur connecté à l’antenne via le câble fourni par Starlink	16	t	2026-09-29 14:53:30.422991+00
17	rsl_alimentation	routeur_starlink	4. ROUTEUR STARLINK	Routeur branché à la place du GSM dans le local technique PV : prise en local technique pour Multiplex P/S et branchée en sortie du disjoncteur « routeur » pour Solar23	17	t	2026-09-29 14:53:30.422991+00
18	qos_emplacement	routeur_qos	5. ROUTEUR QoS	Le routeur QoS est installé dans le bureau du titulaire (FOSA) ou du directeur (ECOFO)	18	t	2026-09-29 14:53:30.422991+00
19	qos_modele	routeur_qos	5. ROUTEUR QoS	Routeur QoS : Ruijie Reyee RG-EG210G-P	19	t	2026-09-29 14:53:30.422991+00
20	qos_abri	routeur_qos	5. ROUTEUR QoS	Routeur installé à l’abri du soleil	20	t	2026-09-29 14:53:30.422991+00
21	qos_raccordement	routeur_qos	5. ROUTEUR QoS	Raccordé via câble Ethernet au routeur Starlink (câble < 100 m)	21	t	2026-09-29 14:53:30.422991+00
22	qos_protection_cable	routeur_qos	5. ROUTEUR QoS	Passage du câble Ethernet évitant les angles vifs, zones de piétinement et sources de chaleur	22	t	2026-09-29 14:53:30.422991+00
23	qos_proprete_cable	routeur_qos	5. ROUTEUR QoS	Passage du câble Ethernet « propre » : fixé aux murs / plafonds	23	t	2026-09-29 14:53:30.422991+00
24	qos_goutte_eau	routeur_qos	5. ROUTEUR QoS	Passage du câble Ethernet en « goutte d’eau » avant l’entrée dans le bâtiment pour éviter les infiltrations d’eau	24	t	2026-09-29 14:53:30.422991+00
25	qos_etancheite	routeur_qos	5. ROUTEUR QoS	Traversée de mur/toiture étanche (presse-étoupe ou passe-câble avec joint silicone)	25	t	2026-09-29 14:53:30.422991+00
26	community_securite	community	6. COMMUNITY FACING	Le routeur Community Facing est installé à l’emplacement prévu	26	t	2026-09-29 14:53:30.422991+00
27	community_alimentation	community	6. COMMUNITY FACING	Son alimentation électrique est protégée et fonctionnelle.	27	t	2026-09-29 14:53:30.422991+00
28	suivi_photos	fonctionnement	B. SUIVI et FONCTIONNEMENT	L’ensemble des photos demandées ont été partagées (voir Annexe)	28	t	2026-09-29 14:53:30.422991+00
29	suivi_plateforme	fonctionnement	B. SUIVI et FONCTIONNEMENT	La plateforme de suivi a été partagée	29	t	2026-09-29 14:53:30.422991+00
30	suivi_pv	fonctionnement	B. SUIVI et FONCTIONNEMENT	Le PV de réception a été partagé	30	t	2026-09-29 14:53:30.422991+00
31	suivi_distance	fonctionnement	B. SUIVI et FONCTIONNEMENT	Le suivi à distance PV est fonctionnel	31	t	2026-09-29 14:53:30.422991+00
32	suivi_formation	fonctionnement	B. SUIVI et FONCTIONNEMENT	La formation des utilisateurs a eu lieu	32	t	2026-09-29 14:53:30.422991+00
\.


--
-- TOC entry 5103 (class 0 OID 69200)
-- Dependencies: 721
-- Data for Name: controle_reponse; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.controle_reponse (reponse_id, fiche_id, controle_id, resultat, observation, action_corrective, corrige, corrige_at, created_at, updated_at) FROM stdin;
897	29	1	na		\N	f	\N	2026-11-03 19:12:22.573631+00	2026-11-03 19:12:22.57364+00
898	29	2	c		\N	f	\N	2026-11-03 19:12:22.575154+00	2026-11-03 19:12:22.575162+00
899	29	3	c		\N	f	\N	2026-11-03 19:12:22.575901+00	2026-11-03 19:12:22.57591+00
900	29	4	nc	L'endroit où il y'a  cabinet technique pas de prise électrique pour brancher le routeur starlink 	\N	f	\N	2026-11-03 19:12:22.576649+00	2026-11-03 19:12:22.576658+00
901	29	5	c		\N	f	\N	2026-11-03 19:12:22.5774+00	2026-11-03 19:12:22.577409+00
902	29	6	c		\N	f	\N	2026-11-03 19:12:22.578119+00	2026-11-03 19:12:22.578127+00
903	29	7	na		\N	f	\N	2026-11-03 19:12:22.578861+00	2026-11-03 19:12:22.57887+00
904	29	8	c		\N	f	\N	2026-11-03 19:12:22.579464+00	2026-11-03 19:12:22.579472+00
905	29	9	c		\N	f	\N	2026-11-03 19:12:22.580002+00	2026-11-03 19:12:22.58001+00
906	29	10	c		\N	f	\N	2026-11-03 19:12:22.580538+00	2026-11-03 19:12:22.580547+00
907	29	11	c		\N	f	\N	2026-11-03 19:12:22.581105+00	2026-11-03 19:12:22.581113+00
908	29	12	c		\N	f	\N	2026-11-03 19:12:22.581625+00	2026-11-03 19:12:22.581633+00
909	29	13	c		\N	f	\N	2026-11-03 19:12:22.58214+00	2026-11-03 19:12:22.582148+00
910	29	14	na		\N	f	\N	2026-11-03 19:12:22.582656+00	2026-11-03 19:12:22.582665+00
911	29	15	c		\N	f	\N	2026-11-03 19:12:22.5832+00	2026-11-03 19:12:22.583208+00
912	29	16	c		\N	f	\N	2026-11-03 19:12:22.583715+00	2026-11-03 19:12:22.583723+00
913	29	17	na		\N	f	\N	2026-11-03 19:12:22.584227+00	2026-11-03 19:12:22.584235+00
914	29	18	c		\N	f	\N	2026-11-03 19:12:22.584778+00	2026-11-03 19:12:22.584786+00
915	29	19	c		\N	f	\N	2026-11-03 19:12:22.585309+00	2026-11-03 19:12:22.585317+00
916	29	20	c		\N	f	\N	2026-11-03 19:12:22.585834+00	2026-11-03 19:12:22.585842+00
917	29	21	c		\N	f	\N	2026-11-03 19:12:22.586365+00	2026-11-03 19:12:22.586373+00
918	29	22	c		\N	f	\N	2026-11-03 19:12:22.586882+00	2026-11-03 19:12:22.58689+00
919	29	23	c		\N	f	\N	2026-11-03 19:12:22.587397+00	2026-11-03 19:12:22.587405+00
920	29	24	c		\N	f	\N	2026-11-03 19:12:22.587913+00	2026-11-03 19:12:22.587921+00
921	29	25	na		\N	f	\N	2026-11-03 19:12:22.588455+00	2026-11-03 19:12:22.588463+00
922	29	26	na		\N	f	\N	2026-11-03 19:12:22.588996+00	2026-11-03 19:12:22.589004+00
923	29	27	na		\N	f	\N	2026-11-03 19:12:22.589516+00	2026-11-03 19:12:22.589524+00
924	29	28	c		\N	f	\N	2026-11-03 19:12:22.590028+00	2026-11-03 19:12:22.590036+00
925	29	29	c		\N	f	\N	2026-11-03 19:12:22.590543+00	2026-11-03 19:12:22.590551+00
926	29	30	c		\N	f	\N	2026-11-03 19:12:22.591056+00	2026-11-03 19:12:22.591064+00
927	29	31	c		\N	f	\N	2026-11-03 19:12:22.591572+00	2026-11-03 19:12:22.59158+00
928	29	32	c		\N	f	\N	2026-11-03 19:12:22.592089+00	2026-11-03 19:12:22.592097+00
929	30	1	c		\N	f	\N	2026-11-03 19:12:37.157282+00	2026-11-03 19:12:37.157301+00
930	30	2	c		\N	f	\N	2026-11-03 19:12:37.157895+00	2026-11-03 19:12:37.157904+00
931	30	3	c		\N	f	\N	2026-11-03 19:12:37.158458+00	2026-11-03 19:12:37.158467+00
932	30	4	c		\N	f	\N	2026-11-03 19:12:37.159001+00	2026-11-03 19:12:37.159009+00
933	30	5	c		\N	f	\N	2026-11-03 19:12:37.159538+00	2026-11-03 19:12:37.159547+00
934	30	6	c		\N	f	\N	2026-11-03 19:12:37.16007+00	2026-11-03 19:12:37.160078+00
935	30	7	c		\N	f	\N	2026-11-03 19:12:37.160604+00	2026-11-03 19:12:37.160612+00
936	30	8	c		\N	f	\N	2026-11-03 19:12:37.161136+00	2026-11-03 19:12:37.161144+00
937	30	9	c		\N	f	\N	2026-11-03 19:12:37.161657+00	2026-11-03 19:12:37.161665+00
938	30	10	c		\N	f	\N	2026-11-03 19:12:37.162176+00	2026-11-03 19:12:37.162184+00
939	30	11	c		\N	f	\N	2026-11-03 19:12:37.162693+00	2026-11-03 19:12:37.162701+00
940	30	12	c		\N	f	\N	2026-11-03 19:12:37.163215+00	2026-11-03 19:12:37.163223+00
941	30	13	c		\N	f	\N	2026-11-03 19:12:37.163742+00	2026-11-03 19:12:37.16375+00
942	30	14	c		\N	f	\N	2026-11-03 19:12:37.164263+00	2026-11-03 19:12:37.164271+00
943	30	15	c		\N	f	\N	2026-11-03 19:12:37.164885+00	2026-11-03 19:12:37.164894+00
944	30	16	c		\N	f	\N	2026-11-03 19:12:37.165445+00	2026-11-03 19:12:37.165453+00
945	30	17	c		\N	f	\N	2026-11-03 19:12:37.165974+00	2026-11-03 19:12:37.165983+00
946	30	18	c		\N	f	\N	2026-11-03 19:12:37.166499+00	2026-11-03 19:12:37.166507+00
947	30	19	c		\N	f	\N	2026-11-03 19:12:37.167027+00	2026-11-03 19:12:37.167036+00
948	30	20	c		\N	f	\N	2026-11-03 19:12:37.167555+00	2026-11-03 19:12:37.167563+00
949	30	21	c		\N	f	\N	2026-11-03 19:12:37.168077+00	2026-11-03 19:12:37.168085+00
950	30	22	c		\N	f	\N	2026-11-03 19:12:37.168609+00	2026-11-03 19:12:37.168618+00
951	30	23	c		\N	f	\N	2026-11-03 19:12:37.169143+00	2026-11-03 19:12:37.169152+00
952	30	24	c		\N	f	\N	2026-11-03 19:12:37.169665+00	2026-11-03 19:12:37.169674+00
953	30	25	c		\N	f	\N	2026-11-03 19:12:37.17019+00	2026-11-03 19:12:37.170198+00
954	30	26	na		\N	f	\N	2026-11-03 19:12:37.17071+00	2026-11-03 19:12:37.170718+00
955	30	27	c		\N	f	\N	2026-11-03 19:12:37.171229+00	2026-11-03 19:12:37.171237+00
956	30	28	c		\N	f	\N	2026-11-03 19:12:37.171735+00	2026-11-03 19:12:37.171743+00
957	30	29	c		\N	f	\N	2026-11-03 19:12:37.172247+00	2026-11-03 19:12:37.172255+00
958	30	30	c		\N	f	\N	2026-11-03 19:12:37.17279+00	2026-11-03 19:12:37.172799+00
959	30	31	c		\N	f	\N	2026-11-03 19:12:37.173331+00	2026-11-03 19:12:37.17334+00
960	30	32	na		\N	f	\N	2026-11-03 19:12:37.173855+00	2026-11-03 19:12:37.173863+00
961	31	1	c		\N	f	\N	2026-11-03 19:12:52.019914+00	2026-11-03 19:12:52.01992+00
962	31	2	c		\N	f	\N	2026-11-03 19:12:52.02036+00	2026-11-03 19:12:52.020366+00
963	31	3	c		\N	f	\N	2026-11-03 19:12:52.0208+00	2026-11-03 19:12:52.020806+00
964	31	4	c		\N	f	\N	2026-11-03 19:12:52.021222+00	2026-11-03 19:12:52.021228+00
965	31	5	c		\N	f	\N	2026-11-03 19:12:52.021627+00	2026-11-03 19:12:52.021634+00
966	31	6	c		\N	f	\N	2026-11-03 19:12:52.022037+00	2026-11-03 19:12:52.022044+00
967	31	7	c		\N	f	\N	2026-11-03 19:12:52.022513+00	2026-11-03 19:12:52.022519+00
968	31	8	c		\N	f	\N	2026-11-03 19:12:52.022915+00	2026-11-03 19:12:52.022921+00
969	31	9	c		\N	f	\N	2026-11-03 19:12:52.023311+00	2026-11-03 19:12:52.023317+00
970	31	10	c		\N	f	\N	2026-11-03 19:12:52.023702+00	2026-11-03 19:12:52.023708+00
971	31	11	c		\N	f	\N	2026-11-03 19:12:52.024098+00	2026-11-03 19:12:52.024105+00
972	31	12	c		\N	f	\N	2026-11-03 19:12:52.024491+00	2026-11-03 19:12:52.024497+00
973	31	13	c		\N	f	\N	2026-11-03 19:12:52.024905+00	2026-11-03 19:12:52.024911+00
974	31	14	nc	Dans l'autre bureau puisqu'il n'y avait pas de multiprise dans le local technique.	\N	f	\N	2026-11-03 19:12:52.025297+00	2026-11-03 19:12:52.025303+00
975	31	15	c		\N	f	\N	2026-11-03 19:12:52.025695+00	2026-11-03 19:12:52.025701+00
976	31	16	c		\N	f	\N	2026-11-03 19:12:52.026085+00	2026-11-03 19:12:52.026091+00
977	31	17	nc	Branché sur une prise de l'autre bureau 	\N	f	\N	2026-11-03 19:12:52.026479+00	2026-11-03 19:12:52.026485+00
978	31	18	nc	Comme il n'y avait pas de multiprise au CDS on l'a mis là où ça va faciliter l'adaptation du câble starlink et étendre la connexion par un autre point d'accès pour couvrir tout le site.	\N	f	\N	2026-11-03 19:12:52.026882+00	2026-11-03 19:12:52.026889+00
979	31	19	nc	RG-EG105GW(T)	\N	f	\N	2026-11-03 19:12:52.027282+00	2026-11-03 19:12:52.027288+00
980	31	20	c		\N	f	\N	2026-11-03 19:12:52.027676+00	2026-11-03 19:12:52.027682+00
981	31	21	c		\N	f	\N	2026-11-03 19:12:52.028072+00	2026-11-03 19:12:52.028078+00
982	31	22	c		\N	f	\N	2026-11-03 19:12:52.028464+00	2026-11-03 19:12:52.028471+00
983	31	23	c		\N	f	\N	2026-11-03 19:12:52.0289+00	2026-11-03 19:12:52.028906+00
984	31	24	c		\N	f	\N	2026-11-03 19:12:52.029305+00	2026-11-03 19:12:52.029311+00
985	31	25	c		\N	f	\N	2026-11-03 19:12:52.0297+00	2026-11-03 19:12:52.029707+00
986	31	26	c		\N	f	\N	2026-11-03 19:12:52.030095+00	2026-11-03 19:12:52.030101+00
987	31	27	c		\N	f	\N	2026-11-03 19:12:52.030485+00	2026-11-03 19:12:52.030491+00
988	31	28	c		\N	f	\N	2026-11-03 19:12:52.03087+00	2026-11-03 19:12:52.030876+00
989	31	29	c		\N	f	\N	2026-11-03 19:12:52.031257+00	2026-11-03 19:12:52.031263+00
990	31	30	c		\N	f	\N	2026-11-03 19:12:52.031735+00	2026-11-03 19:12:52.031741+00
991	31	31	c		\N	f	\N	2026-11-03 19:12:52.032134+00	2026-11-03 19:12:52.03214+00
992	31	32	c		\N	f	\N	2026-11-03 19:12:52.032535+00	2026-11-03 19:12:52.032541+00
\.


--
-- TOC entry 5105 (class 0 OID 69211)
-- Dependencies: 723
-- Data for Name: devises; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.devises (id, description) FROM stdin;
1	EUR
2	USD
\.


--
-- TOC entry 5107 (class 0 OID 69215)
-- Dependencies: 725
-- Data for Name: district; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.district (district_id, province_id, code_odk, nom, type_district, actif, created_at, updated_at) FROM stdin;
1	1	d_bubanza_rugazi_a3f3fe	RUGAZI	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
2	1	d_bubanza_musigati_dd90fa	MUSIGATI	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
3	1	d_bubanza_gihanga_c429b2	GIHANGA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
4	1	d_bubanza_bubanza_c20f8a	BUBANZA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
5	1	d_bubanza_bds_mpanda_f0cbbd	BDS MPANDA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
6	1	d_bubanza_bds_bubanza_4d10c6	BDS BUBANZA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
7	2	d_bujumbura_bds_rwibaga_329bbf	BDS RWIBAGA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
8	2	d_bujumbura_bds_kabezi_c9a4f9	BDS KABEZI	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
9	2	d_bujumbura_bds_isare_b0da13	BDS ISARE	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
10	3	d_bururi_bds_rutovu_660eb5	BDS RUTOVU	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
11	3	d_bururi_bds_matana_dd8843	BDS MATANA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
12	3	d_bururi_bds_bururi_e52280	BDS BURURI	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
13	4	d_cankuzo_bds_murore_27339c	BDS MURORE	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
14	4	d_cankuzo_bds_cankuzo_2e315b	BDS CANKUZO	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
15	5	d_cibitoke_bukinanyana_b2034b	BUKINANYANA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
16	5	d_cibitoke_buganda_3ead1e	BUGANDA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
17	5	d_cibitoke_bds_mabayi_a43a14	BDS MABAYI	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
18	5	d_cibitoke_bds_bukinanyana_c6f80d	BDS BUKINANYANA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
19	6	d_gitega_ryansoro_b7c123	RYANSORO	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
20	6	d_gitega_nyarusange_652ecf	NYARUSANGE	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
21	6	d_gitega_bugendana_4de807	BUGENDANA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
22	6	d_gitega_bds_ryasoro_9080b2	BDS RYASORO	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
23	6	d_gitega_bds_mutaho_95dcad	BDS MUTAHO	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
24	6	d_gitega_bds_kibuye_5918ef	BDS KIBUYE	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
25	6	d_gitega_bds_gitega_46b9e5	BDS GITEGA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
26	7	d_karuzi_bds_nyabikere_a4b310	BDS NYABIKERE	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
27	7	d_karuzi_bds_buhiga_ac278c	BDS BUHIGA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
28	8	d_kayanza_bds_musema_23fb52	BDS MUSEMA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
29	8	d_kayanza_bds_kayanza_2b9356	BDS KAYANZA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
30	8	d_kayanza_bds_gahombo_9cdc23	BDS GAHOMBO	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
31	9	d_kirundo_ntega_c8f0f3	NTEGA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
32	10	d_makamba_bds_nyanza_lac_6e99b9	BDS NYANZA LAC	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
33	10	d_makamba_bds_makamba_c63220	BDS MAKAMBA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
34	11	d_muyinga_mwakiro_3df3bd	MWAKIRO	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
35	11	d_muyinga_muyinga_0d709e	MUYINGA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
36	11	d_muyinga_giteranyi_4e973e	GITERANYI	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
37	11	d_muyinga_gasorwe_6de3bf	GASORWE	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
38	11	d_muyinga_gashoho_4ab9e3	GASHOHO	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
39	11	d_muyinga_buhinyuza_fb9954	BUHINYUZA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
40	11	d_muyinga_bds_muyinga_483526	BDS MUYINGA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
41	11	d_muyinga_bds_giteranyi_79a8dc	BDS GITERANYI	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
42	11	d_muyinga_bds_gashoho_ff70f4	BDS GASHOHO	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
43	12	d_mwaro_bds_kibumbu_ef5b4d	BDS KIBUMBU	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
44	12	d_mwaro_bds_fota_e46171	BDS FOTA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
45	13	d_ngozi_ruhororo_5057b9	RUHORORO	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
46	13	d_ngozi_gashikanwa_c67960	GASHIKANWA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
47	13	d_ngozi_bds_ngozi_380ca4	BDS NGOZI	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
48	13	d_ngozi_bds_kiremba_9fd819	BDS KIREMBA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
49	13	d_ngozi_bds_buye_668bf7	BDS BUYE	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
50	14	d_rumonge_bds_rumonge_7fc399	BDS RUMONGE	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
51	14	d_rumonge_bds_bugarama_1fd3dc	BDS BUGARAMA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
52	15	d_rutana_bds_rutana_8dc899	BDS RUTANA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
53	15	d_rutana_bds_gihofi_d82c21	BDS GIHOFI	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
54	16	d_ruyigi_bds_ruyigi_e8e72b	BDS RUYIGI	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
55	16	d_ruyigi_bds_kinyinya_c738a4	BDS KINYINYA	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
56	16	d_ruyigi_bds_gisuru_85c492	BDS GISURU	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
57	16	d_ruyigi_bds_butezi_22eefa	BDS BUTEZI	\N	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
\.


--
-- TOC entry 5195 (class 0 OID 72530)
-- Dependencies: 823
-- Data for Name: district_sanitaire; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.district_sanitaire (id, description) FROM stdin;
1	Mutaho
2	BDS MUYINGA
3	BDS KINYINYA
4	BDS BUTEZI
5	Bubanza
6	Muyinga
7	Nyabikere
8	Bururi
9	BDS BUGARAMA
10	Gashikanwa
11	BDS GITEGA
12	BDS KIBUYE
13	BDS MPANDA
14	BDS MAKAMBA
15	BDS MUSEMA
16	BDS GIHOFI
17	BDS RUTOVU
18	BDS ISARE
19	BDS KIBUMBU
20	BDS GISURU
21	Buye
22	Fota
23	Kayanza
24	Gasorwe
25	BDS NYABIKERE
26	Nyarusange
27	BDS KAYANZA
28	BDS GAHOMBO
29	Ntega
30	Isare
31	BDS BUKINANYANA
32	Rwibaga
33	Butezi/Butaganzwa
34	Gihofi
35	Ryansoro
36	Kibumbu
37	Cibitoke
38	BDS MATANA
39	Buhiga
40	BDS FOTA
41	BDS RUMONGE
42	Bugendana
43	BDS BUYE
44	Nyanza-Lac
45	Buhinyuza
46	Mabayi
47	BDS NGOZI
48	BDS BURURI
49	BDS KIREMBA
50	BDS CANKUZO
51	Giteranyi
52	Mwakiro
53	BDS RUTANA
54	BDS NYANZA LAC
55	BDS KABEZI
56	Buganda
57	Kibuye
58	Bukinanyana
59	BDS BUHIGA
60	BDS MABAYI
61	Rugazi
62	BDS MUTAHO
63	Gitega
64	Cankuzo
65	Ngozi
66	BDS RUYIGI
67	Rohero
68	Gashoho
69	BDS RYASORO
70	BDS BUBANZA
71	Rutana
72	Mpanda
73	Musigati
74	Ruhororo
75	BDS GITERANYI
76	BDS GASHOHO
77	Kiremba
78	BDS RWIBAGA
79	Murore
80	BDS MURORE
81	Rumonge
82	Musema
83	Bugarama
84	Gahombo
85	Gisuru
86	Kabezi
87	Kinyinya
88	Makamba
89	Ruyigi
90	Matana
\.


--
-- TOC entry 5193 (class 0 OID 72110)
-- Dependencies: 819
-- Data for Name: enrolements_agents; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.enrolements_agents (id, _uuid, telephone_saisi, device_id, date_enrolement) FROM stdin;
\.


--
-- TOC entry 5109 (class 0 OID 69223)
-- Dependencies: 727
-- Data for Name: entrepots; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.entrepots (entrepot_id, nom, province_id, commune_id, zone_id, colline_id, adresse, latitude, longitude, responsable, telephone, email, statut, created_at) FROM stdin;
3	ERICSON DEV	\N	\N	\N	\N	JABE	0.4444000	0.6666600	4	+25766778800	test@gmail.com	t	2026-07-27 16:19:10.227838
1	ericsson	2	9	73	505	Mutimbuzi; Chaussée d'uvila; kajaga	3.3613780	29.3598780	1	+25768685800	eericsson048@gmail.com	t	2026-07-09 16:41:03.690386
\.


--
-- TOC entry 5111 (class 0 OID 69231)
-- Dependencies: 729
-- Data for Name: equipements; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.equipements (id, type_equipement_id, numero_serie, device_id, numero_kit, ligne_service, statut_id, entrepot_id, projet_id, date_fin_garantie, date_creation, date_modification, categorie_kit_id) FROM stdin;
2	1	M1HT00553991	30288aa1-c0f11c1b-98f9e840	KIT4M00514890BRJ	SL-5199695-54270-87	1	\N	\N	\N	2026-07-09 13:07:56.490374+00	2026-07-09 13:07:56.490385+00	\N
3	1	M1HT00553975	5028829f-c0f11c1b-98f9f874	KIT4M0051489252N	SL-5287895-31640-83	1	\N	\N	\N	2026-07-09 13:07:56.508023+00	2026-07-09 13:07:56.50803+00	\N
4	1	M1HT00553986	5028819f-c0f11c1b-98f938e2	KIT4M005148936ME	SL-6257845-18112-75	1	\N	\N	\N	2026-07-09 13:07:56.511554+00	2026-07-09 13:07:56.511561+00	\N
5	1	4PBA01575260	50408d00-06023e1b-182253e0	KIT4016480175WW	SL-DF-7098311-91448-63	1	\N	\N	\N	2026-07-09 13:07:56.515132+00	2026-07-09 13:07:56.515138+00	\N
6	1	4PBA01575261	50409701-06023e1b-18a202c6	KIT401648016HEW	SL-5585655-86698-1	1	\N	\N	\N	2026-07-09 13:07:56.518632+00	2026-07-09 13:07:56.518639+00	\N
7	1	4PBA01876810	00101985-01e16d1b-58526b7f	KIT401959416D6P	SL-5467779-69810-94	1	\N	\N	\N	2026-07-09 13:07:56.522213+00	2026-07-09 13:07:56.52222+00	\N
8	1	4PBA01876766	20980e95-4310591b-589ab813	KIT401959410GYV	SL-5621295-59296-86	1	\N	\N	\N	2026-07-09 13:07:56.525674+00	2026-07-09 13:07:56.52568+00	\N
11	1	4PBA01575293	30100420-06023e1b-182a185b	KIT401648059N2Q	SL-5603559-85618-86	1	\N	\N	\N	2026-07-09 13:07:56.536675+00	2026-07-09 13:07:56.536681+00	\N
12	1	4PBA01876784	40188f97-45017219-58213665	KIT401959407HB3	SL-5547065-43484-80	1	\N	\N	\N	2026-07-09 13:07:56.540169+00	2026-07-09 13:07:56.540175+00	\N
14	1	4PBA01876773	20101b14-4310591b-58223272	KIT401959406NCT	SL-5502851-47456-77	1	\N	\N	\N	2026-07-09 13:07:56.547102+00	2026-07-09 13:07:56.547109+00	\N
15	1	4PBA01820622	30488aa0-04d0011b-98196b26	KIT40190784088E	SL-5603525-46805-74	1	\N	\N	\N	2026-07-09 13:07:56.550703+00	2026-07-09 13:07:56.550713+00	\N
16	1	M1HT00597557	10080813-c0f11c1b-d80903b5	KIT4M00557692YTG	SL-5200000-25982-58	1	\N	\N	\N	2026-07-09 13:07:56.554692+00	2026-07-09 13:07:56.554702+00	\N
17	1	M1HT00597601	5090820a-8211211b-d8a11886	KIT4M00557691CQB	SL-5946501-48468-85	1	\N	\N	\N	2026-07-09 13:07:56.558838+00	2026-07-09 13:07:56.558849+00	\N
18	1	4PBA01876815	50300198-4310591b-589a76ac	KIT401959412PPG	SL-5152019-91006-64	1	\N	\N	\N	2026-07-09 13:07:56.562894+00	2026-07-09 13:07:56.562904+00	\N
21	1	4PBA01878000	20600e1c-0990451b-188a439a	KIT40195940227X	SL-5484204-73209-73	1	\N	\N	\N	2026-07-09 13:07:56.575055+00	2026-07-09 13:07:56.575066+00	\N
22	1	4PBA01877996	10301e8b-4310591b-581a78a8	KIT4019594052VZ	SL-5547104-67045-73	1	\N	\N	\N	2026-07-09 13:07:56.579033+00	2026-07-09 13:07:56.579043+00	\N
23	1	4PBA03286646	50700112-c751551c-d94070bb	KIT403330215MPS	\N	1	\N	\N	\N	2026-07-09 13:07:56.583004+00	2026-07-09 13:07:56.583014+00	\N
25	1	4PBA03286960	30c8031a-4992211c-592464a0	KIT403330461PF2	\N	1	\N	\N	\N	2026-07-09 13:07:56.59142+00	2026-07-09 13:07:56.591431+00	\N
26	1	4PBA03292944	10909104-03c01c1c-185b2ab1	KIT403336247QM6	\N	1	\N	\N	\N	2026-07-09 13:07:56.595465+00	2026-07-09 13:07:56.595476+00	\N
27	1	4PBA03286954	50681993-c751551c-d940657b	KIT403330464P9B	\N	1	\N	\N	\N	2026-07-09 13:07:56.599488+00	2026-07-09 13:07:56.599498+00	\N
28	1	4PBA03331406ZSP	30288909-01f0541c-d9681403	KIT403374407NTS	\N	1	\N	\N	\N	2026-07-09 13:07:56.603839+00	2026-07-09 13:07:56.603854+00	\N
30	1	4PBA03286869	102085a2-07a1281c-591ca4be	KIT4033303747DP	\N	1	\N	\N	\N	2026-07-09 13:07:56.612472+00	2026-07-09 13:07:56.612486+00	\N
31	1	4PBA03286856	00a08c02-45e22c1c-59a485e8	KIT403330384HWS	SL-DF-8734781-13095-64	1	\N	\N	\N	2026-07-09 13:07:56.616901+00	2026-07-09 13:07:56.616915+00	\N
35	1	4PBA03294132	50689a88-c751551c-d9c00251	KIT403337368C6X	SL-5840824-54653-79	1	\N	\N	\N	2026-07-09 13:07:56.633532+00	2026-07-09 13:07:56.633542+00	\N
36	1	4PBA03338793J66	30408787-46c0081c-d8ae6b81	KIT403381481KSX	\N	1	\N	\N	\N	2026-07-09 13:07:56.637571+00	2026-07-09 13:07:56.637581+00	\N
37	1	4PBA03338788X6B	20208783-45e22c1c-59bc64da	KIT403381470GV4	\N	1	\N	\N	\N	2026-07-09 13:07:56.641567+00	2026-07-09 13:07:56.641577+00	\N
38	1	4PBA03286953	00c00c13-c751551c-d9b0b4c6	KIT403330463PB5	\N	1	\N	\N	\N	2026-07-09 13:07:56.645651+00	2026-07-09 13:07:56.645663+00	\N
40	1	4PBA03292871	309803a0-c7e13c1c-999c58c4	KIT403336267P8G	\N	1	\N	\N	\N	2026-07-09 13:07:56.653843+00	2026-07-09 13:07:56.653854+00	\N
41	1	4PBA03328762GPN	00780104-01c2151c-18478982	KIT403371828SFN	\N	1	\N	\N	\N	2026-07-09 13:07:56.65809+00	2026-07-09 13:07:56.658101+00	\N
43	1	4PBA033388067MH	1070901b-01c2151c-18cbe051	KIT403381469TSR	\N	1	\N	\N	\N	2026-07-09 13:07:56.666234+00	2026-07-09 13:07:56.666244+00	\N
46	1	4PBA03292897	50a80d97-48e2541c-d9b8652d	KIT403336268JGX	\N	1	\N	\N	\N	2026-07-09 13:07:56.678447+00	2026-07-09 13:07:56.678457+00	\N
47	1	4PBA0333138854Q	20588894-03220e1c-184383b2	KIT40337441477S	\N	1	\N	\N	\N	2026-07-09 13:07:56.682525+00	2026-07-09 13:07:56.682536+00	\N
48	1	4PBA03293233	3080038e-45b2291c-598ca2a7	KIT4033365549PP	SL-DF-8736982-50205-63	1	\N	\N	\N	2026-07-09 13:07:56.686595+00	2026-07-09 13:07:56.686605+00	\N
52	1	4PBA03292939	50980b02-45e22c1c-59245bec	KIT403336242V7B	\N	1	\N	\N	\N	2026-07-09 13:07:56.702694+00	2026-07-09 13:07:56.702705+00	\N
53	1	4PBA03292981	00601701-00c2151c-18a71079	KIT403336293GCD	\N	1	\N	\N	\N	2026-07-09 13:07:56.70673+00	2026-07-09 13:07:56.706741+00	\N
54	1	4PBA03286916	00b02203-48e2541c-d9b80164	KIT4033303946JJ	SL-DF-8708528-10267-62	1	\N	\N	\N	2026-07-09 13:07:56.710771+00	2026-07-09 13:07:56.710782+00	\N
55	1	4PBA03337336GK9	4078099f-01c2151c-18c759db	KIT403381460RBG	\N	1	\N	\N	\N	2026-07-09 13:07:56.71481+00	2026-07-09 13:07:56.71482+00	\N
56	1	4PBA0333880989B	1038908c-02f0541c-d974c4a6	KIT403381474ZCW	\N	1	\N	\N	\N	2026-07-09 13:07:56.718883+00	2026-07-09 13:07:56.718894+00	\N
58	1	4PBA03328768TH5	00708105-45e22c1c-592c449d	KIT403371818P7Z	\N	1	\N	\N	\N	2026-07-09 13:07:56.727042+00	2026-07-09 13:07:56.727053+00	\N
59	1	4PBA03292992	30b88aa0-c751551c-d930c824	KIT403336286Z28	\N	1	\N	\N	\N	2026-07-09 13:07:56.731064+00	2026-07-09 13:07:56.731074+00	\N
60	1	4PBA03287003	30b88800-c751551c-d930986b	KIT403330500G6T	\N	1	\N	\N	\N	2026-07-09 13:07:56.735069+00	2026-07-09 13:07:56.735079+00	\N
61	1	4PBA03338738F5Q	10781587-00c2151c-181f0a1c	KIT4033814544BX	\N	1	\N	\N	\N	2026-07-09 13:07:56.739062+00	2026-07-09 13:07:56.739072+00	\N
62	1	4PBA03292907	50a81696-48e2541c-d9b8553f	KIT4033362586XX	\N	1	\N	\N	\N	2026-07-09 13:07:56.743269+00	2026-07-09 13:07:56.743279+00	\N
63	1	4PBA03292975	20900506-03c01c1c-18dfd081	KIT403336278C8N	\N	1	\N	\N	\N	2026-07-09 13:07:56.747256+00	2026-07-09 13:07:56.747266+00	\N
64	1	4PBA03293201	10182008-4992211c-5930f314	KIT403336586Z2B	SL-DF-7171147-40956-60	1	\N	\N	\N	2026-07-09 13:07:56.751193+00	2026-07-09 13:07:56.751215+00	\N
65	1	4PBA03286861	10289085-49e2541c-995cba4f	KIT4033303665CX	\N	1	\N	\N	\N	2026-07-09 13:07:56.755219+00	2026-07-09 13:07:56.75523+00	\N
66	1	4PBA03292967	20980fa0-c7e13c1c-991ca909	KIT403336292J9Z	\N	1	\N	\N	\N	2026-07-09 13:07:56.759292+00	2026-07-09 13:07:56.759303+00	\N
67	1	4PBA03287068	20b09f07-48e2541c-d9b40ae7	KIT4033305362JD	\N	1	\N	\N	\N	2026-07-09 13:07:56.763231+00	2026-07-09 13:07:56.763241+00	\N
68	1	4PBA03292916	00509792-c751551c-d9c43207	KIT403336250XFQ	\N	1	\N	\N	\N	2026-07-09 13:07:56.767234+00	2026-07-09 13:07:56.767244+00	\N
70	1	4PBA03287047	10a01f11-45e22c1c-5924f87c	KIT4033305454XB	SL-DF-7972813-32162-59	1	\N	\N	\N	2026-07-09 13:07:56.775215+00	2026-07-09 13:07:56.775226+00	\N
71	1	4PBA03286897	20a01184-45e22c1c-59a497b6	KIT40333036056X	\N	1	\N	\N	\N	2026-07-09 13:07:56.779202+00	2026-07-09 13:07:56.779213+00	\N
72	1	4PBA03286759	50288e84-49e2541c-995c3acd	KIT403330381G7N	\N	1	\N	\N	\N	2026-07-09 13:07:56.783205+00	2026-07-09 13:07:56.783216+00	\N
73	1	4PBA03292991	2068050c-c751551c-d9c01483	KIT403336275MG9	\N	1	\N	\N	\N	2026-07-09 13:07:56.787155+00	2026-07-09 13:07:56.787165+00	\N
76	1	4PBA03292934	20500592-c751551c-d9c424da	KIT403336251C9N	\N	1	\N	\N	\N	2026-07-09 13:07:56.799154+00	2026-07-09 13:07:56.799165+00	\N
77	1	4PBA03286894	20200f10-01c2151c-185768be	KIT403330362VVS	\N	1	\N	\N	\N	2026-07-09 13:07:56.80316+00	2026-07-09 13:07:56.803171+00	\N
79	1	4PBA03338796W5H	1098071b-01f0541c-d9e88a92	KIT403381482QXW	\N	1	\N	\N	\N	2026-07-09 13:07:56.811182+00	2026-07-09 13:07:56.811193+00	\N
82	1	4PBA03286880	4098131d-c191891b-985aaad8	KIT403330378C6V	\N	1	\N	\N	\N	2026-07-09 13:07:56.823251+00	2026-07-09 13:07:56.823262+00	\N
83	1	4PBA03293315	10a81496-48e2541c-d938a695	KIT4033366818BH	SL-6036552-19928-81	1	\N	\N	\N	2026-07-09 13:07:56.827064+00	2026-07-09 13:07:56.82707+00	\N
85	1	4PBA03328754VSZ	30180287-86c15c1c-d968632b	KIT403371829HNN	\N	1	\N	\N	\N	2026-07-09 13:07:56.833912+00	2026-07-09 13:07:56.833918+00	\N
86	1	4PBA03286936	50701794-45b2291c-590cfba2	KIT403330398BWD	\N	1	\N	\N	\N	2026-07-09 13:07:56.837307+00	2026-07-09 13:07:56.837314+00	\N
88	1	4PBA03292870	409808a1-c7e13c1c-999c987d	KIT403336262D7B	\N	1	\N	\N	\N	2026-07-09 13:07:56.844116+00	2026-07-09 13:07:56.844122+00	\N
89	1	4PBA03331400ZS9	20700506-45e22c1c-592ca531	KIT403374410JJM	\N	1	\N	\N	\N	2026-07-09 13:07:56.847527+00	2026-07-09 13:07:56.847533+00	\N
90	1	4PBA03286866	0098811f-c191891b-98da18c6	KIT4033303724TX	\N	1	\N	\N	\N	2026-07-09 13:07:56.850925+00	2026-07-09 13:07:56.850931+00	\N
91	1	4PBA03338737Z8J	3088040a-84c0501c-d9a8cbb0	KIT403381457MBB	\N	1	\N	\N	\N	2026-07-09 13:07:56.854307+00	2026-07-09 13:07:56.854313+00	\N
95	1	4PBA03292972	30980f9a-01e16d1b-58cef4b6	KIT4033362978CR	\N	1	\N	\N	\N	2026-07-09 13:07:56.867984+00	2026-07-09 13:07:56.867991+00	\N
98	1	4PBA03286945	00a08c85-45e22c1c-59a4756c	KIT403330460ZGJ	\N	1	\N	\N	\N	2026-07-09 13:07:56.878236+00	2026-07-09 13:07:56.878242+00	\N
99	1	4PBA03286875	1008848d-01c2151c-185b57aa	KIT403330382BRN	\N	1	\N	\N	\N	2026-07-09 13:07:56.881637+00	2026-07-09 13:07:56.881643+00	\N
100	1	4PBA03286896	4020140f-01c2151c-18571847	KIT403330352VGV	\N	1	\N	\N	\N	2026-07-09 13:07:56.885056+00	2026-07-09 13:07:56.885062+00	\N
103	1	4PBA03286855	10a09c00-45e22c1c-59a48493	KIT40333037367M	\N	1	\N	\N	\N	2026-07-09 13:07:57.130751+00	2026-07-09 13:07:57.130758+00	\N
104	1	4PBA03286903	30b80e87-c751551c-d930a9cb	KIT403330348BQR	\N	1	\N	\N	\N	2026-07-09 13:07:57.134235+00	2026-07-09 13:07:57.134241+00	\N
106	1	4PBA03286961	50700a97-45e22c1c-59ace474	KIT403330462G8C	\N	1	\N	\N	\N	2026-07-09 13:07:57.146256+00	2026-07-09 13:07:57.146262+00	\N
107	1	4PBA03286899	30b01106-48e2541c-d938f1e2	KIT403330350HTP	\N	1	\N	\N	\N	2026-07-09 13:07:57.149734+00	2026-07-09 13:07:57.14974+00	\N
111	1	4PBA03287069	50a81892-48e2541c-d938a695	KIT403330525DT7	\N	1	\N	\N	\N	2026-07-09 13:07:57.163347+00	2026-07-09 13:07:57.163356+00	\N
112	1	4PBA03286902	20a01b13-45e22c1c-59240895	KIT403330349MR5	\N	1	\N	\N	\N	2026-07-09 13:07:57.167009+00	2026-07-09 13:07:57.167018+00	\N
114	1	4PBA03292952	20688814-00c2151c-1823f621	KIT4033362952ZM	\N	1	\N	\N	\N	2026-07-09 13:07:57.174206+00	2026-07-09 13:07:57.174213+00	\N
115	1	4PBA03286998	1080859d-45b2291c-590c128e	KIT403330507VH4	\N	1	\N	\N	\N	2026-07-09 13:07:57.177677+00	2026-07-09 13:07:57.177684+00	\N
116	1	4PBA03338821JW4	00988b1c-01f0541c-d9e88999	KIT4033814657WS	\N	1	\N	\N	\N	2026-07-09 13:07:57.181175+00	2026-07-09 13:07:57.181181+00	\N
117	1	4PBA03294493	4080918f-45b2291c-598cc135	KIT403337761NRD	SL-DF-7191523-31264-52	1	\N	\N	\N	2026-07-09 13:07:57.184555+00	2026-07-09 13:07:57.184562+00	\N
118	1	4PBA03292923	20909f05-03c01c1c-18dba9a6	KIT403336260JKJ	\N	1	\N	\N	\N	2026-07-09 13:07:57.18799+00	2026-07-09 13:07:57.187996+00	\N
121	1	4PBA03292922	10909003-03c01c1c-185b9a82	KIT403336261H4G	\N	1	\N	\N	\N	2026-07-09 13:07:57.198246+00	2026-07-09 13:07:57.198252+00	\N
122	1	4PBA03338778K8P	2070941d-01c2151c-18cbf051	KIT403381476TPP	\N	1	\N	\N	\N	2026-07-09 13:07:57.20166+00	2026-07-09 13:07:57.201666+00	\N
124	1	4PBA033387998V2	3018898e-01f0541c-d96c918c	KIT4033814752NT	\N	1	\N	\N	\N	2026-07-09 13:07:57.208589+00	2026-07-09 13:07:57.208595+00	\N
125	1	4PBA03292909	00188106-4992211c-59307135	KIT403336282SZ9	\N	1	\N	\N	\N	2026-07-09 13:07:57.212016+00	2026-07-09 13:07:57.212022+00	\N
129	1	4PBA03328771X5G	00281912-01f0541c-d968f6dc	KIT403371816CZN	\N	1	\N	\N	\N	2026-07-09 13:07:57.225727+00	2026-07-09 13:07:57.225733+00	\N
131	1	4PBA03292959	10100624-4992211c-59b045ed	KIT4033362877GV	\N	1	\N	\N	\N	2026-07-09 13:07:57.23265+00	2026-07-09 13:07:57.232656+00	\N
132	1	4PBA03292973	20b80f9e-c751551c-d9b08908	KIT403336294KTP	\N	1	\N	\N	\N	2026-07-09 13:07:57.236032+00	2026-07-09 13:07:57.236038+00	\N
135	1	4PBA03338739QBF	50780088-00c2151c-181fb80b	KIT403381456S2R	\N	1	\N	\N	\N	2026-07-09 13:07:57.246219+00	2026-07-09 13:07:57.246226+00	\N
136	1	4PBA03331403S2C	00a08c8e-04220e1c-d8de7947	KIT403374408G87	\N	1	\N	\N	\N	2026-07-09 13:07:57.249628+00	2026-07-09 13:07:57.249634+00	\N
137	1	4PBA03292971	30b8029e-c751551c-d9b0f821	KIT403336274VPM	\N	1	\N	\N	\N	2026-07-09 13:07:57.253013+00	2026-07-09 13:07:57.253019+00	\N
138	1	4PBA03286940	0080198e-45b2291c-598c6393	KIT403330396TG7	\N	1	\N	\N	\N	2026-07-09 13:07:57.256349+00	2026-07-09 13:07:57.256355+00	\N
139	1	4PBA03286904	00c01615-c751551c-d93095cc	KIT403330402444	\N	1	\N	\N	\N	2026-07-09 13:07:57.259743+00	2026-07-09 13:07:57.25975+00	\N
140	1	4PBA03292818	30188896-49e2541c-99e44879	KIT403336270WWJ	\N	1	\N	\N	\N	2026-07-09 13:07:57.263133+00	2026-07-09 13:07:57.26314+00	\N
141	1	4PBA03292965	00982202-45e22c1c-5928e038	KIT403336290J4N	\N	1	\N	\N	\N	2026-07-09 13:07:57.266538+00	2026-07-09 13:07:57.266545+00	\N
143	1	4PBA03294470	10889c8f-c751551c-d9389b6a	KIT403337794CFP	SL-5840787-41591-84	1	\N	\N	\N	2026-07-09 13:07:57.273287+00	2026-07-09 13:07:57.273294+00	\N
145	1	4PBA0333881665T	30b08708-00c2151c-18137a09	KIT4033814638KV	\N	1	\N	\N	\N	2026-07-09 13:07:57.28013+00	2026-07-09 13:07:57.280136+00	\N
146	1	4PBA03286876	40681e91-c751551c-d9c0653d	KIT403330375WDH	\N	1	\N	\N	\N	2026-07-09 13:07:57.283545+00	2026-07-09 13:07:57.283551+00	\N
147	1	4PBA03287004	00b80084-c751551c-d930986b	KIT40333050385S	\N	1	\N	\N	\N	2026-07-09 13:07:57.286925+00	2026-07-09 13:07:57.286931+00	\N
148	1	4PBA03286848	4028210b-07a1281c-599c81d6	KIT4033303919DZ	\N	1	\N	\N	\N	2026-07-09 13:07:57.290347+00	2026-07-09 13:07:57.290353+00	\N
149	1	4PBA03331411DTQ	2060890c-00c2151c-18239bca	KIT403374398DFS	\N	1	\N	\N	\N	2026-07-09 13:07:57.29371+00	2026-07-09 13:07:57.293716+00	\N
150	1	4PBA03286957	30881b16-45b2291c-590c60de	KIT403330465MHF	\N	1	\N	\N	\N	2026-07-09 13:07:57.297193+00	2026-07-09 13:07:57.297199+00	\N
151	1	4PBA03294490	1030200f-c7e13c1c-999c26a8	KIT403337787Q57	SL-6364425-82465-80	1	\N	\N	\N	2026-07-09 13:07:57.300582+00	2026-07-09 13:07:57.300589+00	\N
152	1	4PBA03292935	30509694-c751551c-d9c49287	KIT403336255WDD	\N	1	\N	\N	\N	2026-07-09 13:07:57.30397+00	2026-07-09 13:07:57.303976+00	\N
153	1	4PBA03338815JG8	00380014-45e22c1c-5938a466	KIT403381473X7V	\N	1	\N	\N	\N	2026-07-09 13:07:57.307372+00	2026-07-09 13:07:57.307378+00	\N
154	1	4PBA03286868	40709197-45e22c1c-592cb39a	KIT403330379RW2	\N	1	\N	\N	\N	2026-07-09 13:07:57.310734+00	2026-07-09 13:07:57.31074+00	\N
155	1	4PBA03294126	2088050f-c751551c-d93cc192	KIT40333737047N	SL-6257446-32324-73	1	\N	\N	\N	2026-07-09 13:07:57.314128+00	2026-07-09 13:07:57.314134+00	\N
156	1	4PBA03292943	0098990d-45e22c1c-592409e0	KIT403336253HVQ	\N	1	\N	\N	\N	2026-07-09 13:07:57.317549+00	2026-07-09 13:07:57.317555+00	\N
158	1	4PBA03287059	00a00b16-c191891b-98da2461	KIT403330535T24	\N	1	\N	\N	\N	2026-07-09 13:07:57.324323+00	2026-07-09 13:07:57.32433+00	\N
159	1	4PBA03286872	00288c12-05220e1c-1827a195	KIT403330383KF9	\N	1	\N	\N	\N	2026-07-09 13:07:57.327778+00	2026-07-09 13:07:57.327785+00	\N
160	1	4PBA03292914	30180598-49e2541c-99e43904	KIT4033362664KT	\N	1	\N	\N	\N	2026-07-09 13:07:57.331271+00	2026-07-09 13:07:57.331277+00	\N
163	1	4PBA03292968	20680415-00c2151c-18a3e666	KIT403336276M7P	\N	1	\N	\N	\N	2026-07-09 13:07:57.341591+00	2026-07-09 13:07:57.341598+00	\N
164	1	4PBA03286895	30201b10-01c2151c-18d7b876	KIT403330361V7D	\N	1	\N	\N	\N	2026-07-09 13:07:57.345069+00	2026-07-09 13:07:57.345075+00	\N
165	1	4PBA03294473	50300ca0-c7e13c1c-991cc55a	KIT4033377966NB	SL-5932956-63545-87	1	\N	\N	\N	2026-07-09 13:07:57.348525+00	2026-07-09 13:07:57.348532+00	\N
166	1	4PBA03292816	00180a93-49e2541c-996439b4	KIT4033362639DH	\N	1	\N	\N	\N	2026-07-09 13:07:57.351973+00	2026-07-09 13:07:57.35198+00	\N
167	1	4PBA03286889	20980492-01e16d1b-584e5477	KIT403330353XNT	\N	1	\N	\N	\N	2026-07-09 13:07:57.355378+00	2026-07-09 13:07:57.355384+00	\N
168	1	4PBA03338798NGN	1018158c-01f0541c-d9ecc24d	KIT403381478NZC	\N	1	\N	\N	\N	2026-07-09 13:07:57.358835+00	2026-07-09 13:07:57.358842+00	\N
169	1	4PBA03287073	40a01518-c191891b-98dac590	KIT4033305286SM	\N	1	\N	\N	\N	2026-07-09 13:07:57.362286+00	2026-07-09 13:07:57.362293+00	\N
170	1	4PBA03331394HCP	30401a8f-46c0081c-d8329139	KIT403374418FXF	\N	1	\N	\N	\N	2026-07-09 13:07:57.365618+00	2026-07-09 13:07:57.365624+00	\N
171	1	4PBA03287010	20a00f87-45e22c1c-59a447cc	KIT403330533D45	\N	1	\N	\N	\N	2026-07-09 13:07:57.36903+00	2026-07-09 13:07:57.369037+00	\N
172	1	4PBA03338801P8P	20389514-45e22c1c-593863cf	KIT403381472KMW	\N	1	\N	\N	\N	2026-07-09 13:07:57.372462+00	2026-07-09 13:07:57.372469+00	\N
173	1	4PBA03292932	50388e0b-45e22c1c-5938c336	KIT403336291JH8	\N	1	\N	\N	\N	2026-07-09 13:07:57.375865+00	2026-07-09 13:07:57.375871+00	\N
174	1	4PBA03293179	30688a02-c751551c-d9c0c37d	KIT403336556RCT	SL-DF-6549211-69581-65	1	\N	\N	\N	2026-07-09 13:07:57.379246+00	2026-07-09 13:07:57.379252+00	\N
176	1	4PBA03338795G4S	4098131c-01f0541c-d9e80be0	KIT403381483KMN	\N	1	\N	\N	\N	2026-07-09 13:07:57.386086+00	2026-07-09 13:07:57.386092+00	\N
177	1	4PBA03286955	20680e93-c751551c-d940a584	KIT40333046692F	\N	1	\N	\N	\N	2026-07-09 13:07:57.389475+00	2026-07-09 13:07:57.389481+00	\N
179	1	4PBA03287070	30700f95-45b2291c-590cfb1e	KIT403330522G6Z	\N	1	\N	\N	\N	2026-07-09 13:07:57.396286+00	2026-07-09 13:07:57.396292+00	\N
180	1	4PBA03286887	10b01f0b-48e2541c-d9b81155	KIT403330356GXC	\N	1	\N	\N	\N	2026-07-09 13:07:57.39969+00	2026-07-09 13:07:57.399697+00	\N
181	1	4PBA03286879	00709791-45b2291c-590c99a1	KIT4033303717WB	\N	1	\N	\N	\N	2026-07-09 13:07:57.403076+00	2026-07-09 13:07:57.403082+00	\N
182	1	4PBA03287057	00b89a96-c751551c-d9307780	KIT403330538VVV	\N	1	\N	\N	\N	2026-07-09 13:07:57.406488+00	2026-07-09 13:07:57.406494+00	\N
183	1	4PBA03338803SH5	00389915-45e22c1c-59b8225f	KIT403381480WBG	\N	1	\N	\N	\N	2026-07-09 13:07:57.409844+00	2026-07-09 13:07:57.40985+00	\N
186	1	4PBA03338812W7K	4080840a-48e2541c-d9d002af	KIT403381468NVV	\N	1	\N	\N	\N	2026-07-09 13:07:57.420109+00	2026-07-09 13:07:57.420115+00	\N
187	1	4PBA03286993	00c00d15-c751551c-d9303518	KIT403330508XCZ	\N	1	\N	\N	\N	2026-07-09 13:07:57.423487+00	2026-07-09 13:07:57.423494+00	\N
189	1	4PBA03338791JKF	50809a08-48e2541c-d9d061a4	KIT403381466G5T	\N	1	\N	\N	\N	2026-07-09 13:07:57.430408+00	2026-07-09 13:07:57.430414+00	\N
190	1	4PBA0333880479F	2070931d-01c2151c-18cb1006	KIT403381477548	\N	1	\N	\N	\N	2026-07-09 13:07:57.433721+00	2026-07-09 13:07:57.433727+00	\N
192	1	4PBA03286878	30681b92-c751551c-d9c08531	KIT4033303807NF	\N	1	\N	\N	\N	2026-07-09 13:07:57.440393+00	2026-07-09 13:07:57.440399+00	\N
193	1	4PBA03292956	20388784-45e22c1c-593884ab	KIT403336296VKT	\N	1	\N	\N	\N	2026-07-09 13:07:57.443768+00	2026-07-09 13:07:57.443774+00	\N
194	1	4PBA03331405NSG	30280408-01f0541c-d96825b2	KIT403374406GBW	\N	1	\N	\N	\N	2026-07-09 13:07:57.447113+00	2026-07-09 13:07:57.447119+00	\N
195	1	4PBA03292951	40501291-c751551c-d94445e8	KIT403336289H9M	\N	1	\N	\N	\N	2026-07-09 13:07:57.450497+00	2026-07-09 13:07:57.450503+00	\N
197	1	4PBA03286931	40200910-01c2151c-18d7b76b	KIT403330401VM8	\N	1	\N	\N	\N	2026-07-09 13:07:57.457137+00	2026-07-09 13:07:57.457143+00	\N
199	1	4PBA03286891	50388b20-45e22c1c-59b8d36d	KIT403330358Q7C	\N	1	\N	\N	\N	2026-07-09 13:07:57.463822+00	2026-07-09 13:07:57.463829+00	\N
201	1	4PBA03331384RW8	10281310-05220e1c-1827c3dc	KIT4033744179VW	\N	1	\N	\N	\N	2026-07-09 13:07:57.47056+00	2026-07-09 13:07:57.470567+00	\N
202	1	4PBA03286888	4098841f-c191891b-98da382f	KIT4033303654NK	\N	1	\N	\N	\N	2026-07-09 13:07:57.709761+00	2026-07-09 13:07:57.709775+00	\N
203	1	4PBA03294482	40688388-c751551c-d9407489	KIT403337800TX8	SL-5791841-74741-83	1	\N	\N	\N	2026-07-09 13:07:57.722146+00	2026-07-09 13:07:57.722157+00	\N
204	1	4PBA03292901	00188192-49e2541c-99e42888	KIT403336265JDV	\N	1	\N	\N	\N	2026-07-09 13:07:57.726236+00	2026-07-09 13:07:57.726246+00	\N
205	1	4PBA03338814G99	00389816-45e22c1c-59381301	KIT4033814625GP	\N	1	\N	\N	\N	2026-07-09 13:07:57.730209+00	2026-07-09 13:07:57.73022+00	\N
206	1	4PBA03292915	40500891-c751551c-d9c4e400	KIT4033362565PM	\N	1	\N	\N	\N	2026-07-09 13:07:57.73421+00	2026-07-09 13:07:57.734221+00	\N
207	1	4PBA03294478	00281684-45e22c1c-59bc1148	KIT403337788MF9	SL-5719029-80378-84	1	\N	\N	\N	2026-07-09 13:07:57.738176+00	2026-07-09 13:07:57.738187+00	\N
208	1	4PBA03338736WT4	30701a0e-45e22c1c-59ac455b	KIT4033814596VS	\N	1	\N	\N	\N	2026-07-09 13:07:57.742289+00	2026-07-09 13:07:57.7423+00	\N
209	1	4PBA03287072	00701694-45b2291c-590c7b8a	KIT403330531B7Z	\N	1	\N	\N	\N	2026-07-09 13:07:57.746239+00	2026-07-09 13:07:57.746249+00	\N
211	1	4PBA03328752BGQ	10181f85-86c15c1c-d9e8d47a	KIT403371819JHN	\N	1	\N	\N	\N	2026-07-09 13:07:57.754087+00	2026-07-09 13:07:57.754098+00	\N
212	1	4PBA033388006DR	4018858e-01f0541c-d96c918c	KIT403381471BT9	\N	1	\N	\N	\N	2026-07-09 13:07:57.757941+00	2026-07-09 13:07:57.757951+00	\N
213	1	4PBA03294526	10900693-03c01c1c-185f40b9	KIT403337779BXD	SL-DF-6839687-17561-75	1	\N	\N	\N	2026-07-09 13:07:57.761825+00	2026-07-09 13:07:57.761835+00	\N
214	1	4PBA03286948	00708214-45b2291c-598c994f	KIT403330501GTT	\N	1	\N	\N	\N	2026-07-09 13:07:57.765802+00	2026-07-09 13:07:57.765812+00	\N
215	1	4PBA03287006	50a81990-48e2541c-d9382652	KIT403330506V8S	\N	1	\N	\N	\N	2026-07-09 13:07:57.769792+00	2026-07-09 13:07:57.769802+00	\N
216	1	4PBA03292926	20c89495-45e22c1c-599c5956	KIT403336259SMW	\N	1	\N	\N	\N	2026-07-09 13:07:57.773821+00	2026-07-09 13:07:57.773831+00	\N
218	1	4PBA03287062	50a00012-45e22c1c-5924d68e	KIT403330534SVX	\N	1	\N	\N	\N	2026-07-09 13:07:57.781725+00	2026-07-09 13:07:57.781735+00	\N
219	1	4PBA03292997	10188493-49e2541c-99e46825	KIT403336279Q5S	\N	1	\N	\N	\N	2026-07-09 13:07:57.785693+00	2026-07-09 13:07:57.785704+00	\N
221	1	4PBA03292987	10908305-03c01c1c-185f501c	KIT403336288D6G	\N	1	\N	\N	\N	2026-07-09 13:07:57.793798+00	2026-07-09 13:07:57.793809+00	\N
223	1	4PBA03294554	40181593-49e2541c-99643ad1	KIT403337806S87	SL-5989033-67368-92	1	\N	\N	\N	2026-07-09 13:07:57.801833+00	2026-07-09 13:07:57.801843+00	\N
225	1	4PBA03292862	10508692-c751551c-d9c4f33c	KIT403336249JDH	\N	1	\N	\N	\N	2026-07-09 13:07:57.810176+00	2026-07-09 13:07:57.810187+00	\N
228	1	4PBA03292974	0098980e-45e22c1c-592479d9	KIT40333628072T	\N	1	\N	\N	\N	2026-07-09 13:07:57.822292+00	2026-07-09 13:07:57.822303+00	\N
230	1	4PBA03328703772	00180d84-86c15c1c-d9e8a37b	KIT403371830QRJ	\N	1	\N	\N	\N	2026-07-09 13:07:57.830336+00	2026-07-09 13:07:57.830346+00	\N
231	1	4PBA03287048	10a01512-45e22c1c-59a4f796	KIT4033304684KP	\N	1	\N	\N	\N	2026-07-09 13:07:57.834316+00	2026-07-09 13:07:57.834326+00	\N
232	1	4PBA03292865	40a80696-48e2541c-d9388581	KIT403336252ZTF	\N	1	\N	\N	\N	2026-07-09 13:07:57.838224+00	2026-07-09 13:07:57.838235+00	\N
233	1	4PBA03338780GBP	4038138b-02f0541c-d974a625	KIT403381495Q96	\N	1	\N	\N	\N	2026-07-09 13:07:57.842179+00	2026-07-09 13:07:57.842189+00	\N
234	1	4PBA03292946	10909d05-03c01c1c-18dba9ac	KIT403336246FMT	\N	1	\N	\N	\N	2026-07-09 13:07:57.846121+00	2026-07-09 13:07:57.846131+00	\N
235	1	4PBA03338735682	3070881a-45e22c1c-592ce43e	KIT403381455PWW	\N	1	\N	\N	\N	2026-07-09 13:07:57.850232+00	2026-07-09 13:07:57.850243+00	\N
239	1	4PBA03294499	00680095-c751551c-d94014d4	KIT403337801NSB	SL-5665267-67780-90	1	\N	\N	\N	2026-07-09 13:07:57.865337+00	2026-07-09 13:07:57.865344+00	\N
241	1	4PBA03328770DNB	00708d05-45e22c1c-592c33ce	KIT403371817GR2	\N	1	\N	\N	\N	2026-07-09 13:07:57.872571+00	2026-07-09 13:07:57.872579+00	\N
244	1	4PBA03292912	20189699-49e2541c-99641785	KIT403336271F9M	\N	1	\N	\N	\N	2026-07-09 13:07:57.88346+00	2026-07-09 13:07:57.883467+00	\N
246	1	4PBA03292905	10c0901c-c751551c-d9b0d368	KIT403336243BRB	\N	1	\N	\N	\N	2026-07-09 13:07:57.890411+00	2026-07-09 13:07:57.890417+00	\N
248	1	4PBA03292969	10689114-00c2151c-1823c5c6	KIT403336272N6G	\N	1	\N	\N	\N	2026-07-09 13:07:57.897326+00	2026-07-09 13:07:57.897333+00	\N
249	1	4PBA03286959	40509197-c751551c-d944c355	KIT403330505G2P	\N	1	\N	\N	\N	2026-07-09 13:07:57.900927+00	2026-07-09 13:07:57.900935+00	\N
252	1	4PBA03286923	40a81393-48e2541c-d9b8b5ab	KIT403330395ZJR	SL-DF-8708823-93648-74	1	\N	\N	\N	2026-07-09 13:07:57.911636+00	2026-07-09 13:07:57.911644+00	\N
254	1	4PBA03286984	40089d90-01c2151c-18db850b	KIT403330524CSB	\N	1	\N	\N	\N	2026-07-09 13:07:57.918809+00	2026-07-09 13:07:57.918817+00	\N
258	1	4PBA03292869	20380485-45e22c1c-59b8846b	KIT4033362576F8	\N	1	\N	\N	\N	2026-07-09 13:07:57.932962+00	2026-07-09 13:07:57.93297+00	\N
259	1	4PBA03294559	10288584-45e22c1c-593c20e2	KIT403337798T5V	SL-5791847-27777-96	1	\N	\N	\N	2026-07-09 13:07:57.936565+00	2026-07-09 13:07:57.936573+00	\N
260	1	4PBA03293278	40c81e92-45b2291c-187f247d	KIT403336574FT8	SL-DF-8002075-95818-61	1	\N	\N	\N	2026-07-09 13:07:57.94019+00	2026-07-09 13:07:57.940198+00	\N
262	1	4PBA03338810QGF	10809c09-48e2541c-d9d0218e	KIT403381467P4K	\N	1	\N	\N	\N	2026-07-09 13:07:57.947387+00	2026-07-09 13:07:57.947395+00	\N
266	1	4PBA03286900	10a01e13-45e22c1c-59a44737	KIT403330351T4H	\N	1	\N	\N	\N	2026-07-09 13:07:57.961714+00	2026-07-09 13:07:57.961721+00	\N
268	1	4PBA03286883	30289f85-49e2541c-995c5a70	KIT40333036447N	\N	1	\N	\N	\N	2026-07-09 13:07:57.969022+00	2026-07-09 13:07:57.969029+00	\N
269	1	4PBA03292918	40c0921d-c751551c-d930538a	KIT403336264WTD	\N	1	\N	\N	\N	2026-07-09 13:07:57.972627+00	2026-07-09 13:07:57.972635+00	\N
271	1	4PBA03338818MZ7	1070061d-01c2151c-18cba18d	KIT403381464D7C	\N	1	\N	\N	\N	2026-07-09 13:07:57.980025+00	2026-07-09 13:07:57.980036+00	\N
272	1	4PBA033313912WV	30a00e8e-04220e1c-d8decbd9	KIT403374419NCS	\N	1	\N	\N	\N	2026-07-09 13:07:57.983963+00	2026-07-09 13:07:57.983973+00	\N
273	1	4PBA03286999	20c8898a-4992211c-59249336	KIT403330504D45	\N	1	\N	\N	\N	2026-07-09 13:07:57.988111+00	2026-07-09 13:07:57.988122+00	\N
274	1	4PBA03294548	509081a1-45e22c1c-59a8927e	KIT403337808KZS	SL-5772919-29020-78	1	\N	\N	\N	2026-07-09 13:07:57.992298+00	2026-07-09 13:07:57.992308+00	\N
276	1	4PBA033387314TC	20181b8f-01f0541c-d9ec826f	KIT403381458ZSJ	\N	1	\N	\N	\N	2026-07-09 13:07:58.000361+00	2026-07-09 13:07:58.000371+00	\N
277	1	4PBA03286881	00708d16-45b2291c-590c19af	KIT4033303706F7	\N	1	\N	\N	\N	2026-07-09 13:07:58.004426+00	2026-07-09 13:07:58.004436+00	\N
278	1	4PBA03287050	20700e94-45b2291c-590c7b8a	KIT403330542V42	\N	1	\N	\N	\N	2026-07-09 13:07:58.008481+00	2026-07-09 13:07:58.008492+00	\N
279	1	4PBA03294565	20c80303-45b2291c-18ffb2db	KIT403337810CCX	SL-5736338-16678-88	1	\N	\N	\N	2026-07-09 13:07:58.012696+00	2026-07-09 13:07:58.012707+00	\N
282	1	4PBA03286826	40389120-45e22c1c-593843d7	KIT403330359GZP	\N	1	\N	\N	\N	2026-07-09 13:07:58.024726+00	2026-07-09 13:07:58.024737+00	\N
283	1	4PBA03292921	10989e0c-45e22c1c-59a4889f	KIT40333624849Q	\N	1	\N	\N	\N	2026-07-09 13:07:58.028768+00	2026-07-09 13:07:58.028778+00	\N
284	1	4PBA03286858	10c08614-c751551c-d9b0e3c2	KIT403330367GMM	\N	1	\N	\N	\N	2026-07-09 13:07:58.0327+00	2026-07-09 13:07:58.032711+00	\N
285	1	4PBA03287021	00b89a8e-c751551c-d9309740	KIT403330527WCP	\N	1	\N	\N	\N	2026-07-09 13:07:58.0367+00	2026-07-09 13:07:58.036711+00	\N
287	1	4PBA03286859	00c01913-c751551c-d9b0e5a8	KIT4033303682JD	\N	1	\N	\N	\N	2026-07-09 13:07:58.044678+00	2026-07-09 13:07:58.044688+00	\N
289	1	4PBA03286689	20b01a0c-48e2541c-d93891d7	KIT403330186N45	\N	1	\N	\N	\N	2026-07-09 13:07:58.05263+00	2026-07-09 13:07:58.052641+00	\N
290	1	4PBA03287060	20b8119d-c7e13c1c-999885e0	KIT403330547KJP	\N	1	\N	\N	\N	2026-07-09 13:07:58.05658+00	2026-07-09 13:07:58.056591+00	\N
291	1	4PBA03286886	50b0160a-48e2541c-d9b83007	KIT403330369HXH	\N	1	\N	\N	\N	2026-07-09 13:07:58.060584+00	2026-07-09 13:07:58.060594+00	\N
292	1	4PBA03286882	40281f82-49e2541c-99e05003	KIT4033303548GQ	\N	1	\N	\N	\N	2026-07-09 13:07:58.064687+00	2026-07-09 13:07:58.064698+00	\N
295	1	4PBA03286862	10288484-49e2541c-995c4bc1	KIT403330377D6X	\N	1	\N	\N	\N	2026-07-09 13:07:58.076671+00	2026-07-09 13:07:58.076682+00	\N
298	1	4PBA03287013	40700796-45b2291c-598cda11	KIT403330499NDV	\N	1	\N	\N	\N	2026-07-09 13:07:58.088532+00	2026-07-09 13:07:58.088543+00	\N
303	1	4PBA03286874	50088b8e-01c2151c-18dba632	KIT40333035598G	\N	1	\N	\N	\N	2026-07-09 13:07:58.357752+00	2026-07-09 13:07:58.357763+00	\N
305	1	4PBA03286938	00700004-45b2291c-590c0a3e	KIT403330397628	\N	1	\N	\N	\N	2026-07-09 13:07:58.366262+00	2026-07-09 13:07:58.366272+00	\N
306	1	4PBA03293338	20900305-03c01c1c-185f000f	KIT403336607P9Q	SL-DF-6891857-22566-73	1	\N	\N	\N	2026-07-09 13:07:58.370503+00	2026-07-09 13:07:58.370514+00	\N
307	1	4PBA03286885	20b0030c-48e2541c-d9b81239	KIT403330363F4T	\N	1	\N	\N	\N	2026-07-09 13:07:58.37469+00	2026-07-09 13:07:58.3747+00	\N
308	1	4PBA03292937	10689d0c-c751551c-d9c0b289	KIT403336254BJH	\N	1	\N	\N	\N	2026-07-09 13:07:58.378886+00	2026-07-09 13:07:58.378897+00	\N
309	1	4PBA03292982	40a89197-48e2541c-d938a4a1	KIT403336285NF7	\N	1	\N	\N	\N	2026-07-09 13:07:58.383031+00	2026-07-09 13:07:58.383042+00	\N
310	1	4PBA03293010	10c0911d-c751551c-d93073ea	KIT403336273Q9H	\N	1	\N	\N	\N	2026-07-09 13:07:58.3872+00	2026-07-09 13:07:58.38721+00	\N
311	1	4PBA03293001	50988d9e-c7e13c1c-991cf70a	KIT403336277WXF	\N	1	\N	\N	\N	2026-07-09 13:07:58.391336+00	2026-07-09 13:07:58.391347+00	\N
312	1	4PBA03294572	50808b19-00c2151c-189ff2cc	KIT4033378037J6	SL-5809415-61999-91	1	\N	\N	\N	2026-07-09 13:07:58.395454+00	2026-07-09 13:07:58.395464+00	\N
313	1	4PBA03338787NKQ	30201c82-45e22c1c-593c8617	KIT403381479888	\N	1	\N	\N	\N	2026-07-09 13:07:58.399597+00	2026-07-09 13:07:58.399608+00	\N
315	1	4PBA03292917	00508b91-c751551c-d9c4330c	KIT4033362842ZQ	\N	1	\N	\N	\N	2026-07-09 13:07:58.407887+00	2026-07-09 13:07:58.407897+00	\N
317	1	4PBA03287052	30c88909-4992211c-5924c39e	KIT403330541BXM	\N	1	\N	\N	\N	2026-07-09 13:07:58.416219+00	2026-07-09 13:07:58.416229+00	\N
318	1	4PBA03286893	50c80117-4992211c-59a49345	KIT403330357494	\N	1	\N	\N	\N	2026-07-09 13:07:58.42035+00	2026-07-09 13:07:58.42036+00	\N
319	1	4PBA03331392M57	30a0938f-04220e1c-d85e7a31	KIT4033744155DB	\N	1	\N	\N	\N	2026-07-09 13:07:58.424535+00	2026-07-09 13:07:58.424546+00	\N
320	1	4PBA03292927	10a81495-48e2541c-d938a611	KIT4033362459ZB	\N	1	\N	\N	\N	2026-07-09 13:07:58.428688+00	2026-07-09 13:07:58.428699+00	\N
321	1	4PBA03287016	20509698-c751551c-d9c49287	KIT403330502XMC	\N	1	\N	\N	\N	2026-07-09 13:07:58.432855+00	2026-07-09 13:07:58.432866+00	\N
322	1	4PBA03294567	50680c97-c751551c-d9c044ad	KIT403337799MH7	SL-5702647-84920-79	1	\N	\N	\N	2026-07-09 13:07:58.437059+00	2026-07-09 13:07:58.43707+00	\N
324	1	4PBA03286756	50b00d09-48e2541c-d9b8404a	KIT4033302337JW	\N	1	\N	\N	\N	2026-07-09 13:07:58.445494+00	2026-07-09 13:07:58.445504+00	\N
325	1	4PBA03298061	2088a105-c751551c-d938db41	KIT403341123J9D	\N	1	\N	\N	\N	2026-07-09 13:07:58.449809+00	2026-07-09 13:07:58.449821+00	\N
326	1	4PBA03299316	40889c85-c751551c-d938ab9a	KIT403342246MJF	\N	1	\N	\N	\N	2026-07-09 13:07:58.454001+00	2026-07-09 13:07:58.454013+00	\N
327	1	4PBA03298067	10a885a3-48e2541c-d9b8a4d5	KIT403341109PVN	\N	1	\N	\N	\N	2026-07-09 13:07:58.458219+00	2026-07-09 13:07:58.458229+00	\N
328	1	4PBA03218362	30201183-c840511c-99ccb368	KIT403264374WTW	\N	1	\N	\N	\N	2026-07-09 13:07:58.462383+00	2026-07-09 13:07:58.462394+00	\N
329	1	4PBA03299326	50780c98-c751551c-d9bc5853	KIT403342238Z9N	\N	1	\N	\N	\N	2026-07-09 13:07:58.466561+00	2026-07-09 13:07:58.466571+00	\N
330	1	4PBA03299375	50909718-03c01c1c-18db69c2	KIT403342277SRZ	\N	1	\N	\N	\N	2026-07-09 13:07:58.470708+00	2026-07-09 13:07:58.470718+00	\N
331	1	4PBA03286766	00709983-87f1091c-181b9052	KIT4033302272T4	\N	1	\N	\N	\N	2026-07-09 13:07:58.474879+00	2026-07-09 13:07:58.47489+00	\N
333	1	4PBA03286814	20c08815-c751551c-d9309425	KIT403330262Z6S	\N	1	\N	\N	\N	2026-07-09 13:07:58.483227+00	2026-07-09 13:07:58.483238+00	\N
334	1	4PBA03286796	10301318-01c2151c-1857b081	KIT4033302699H6	\N	1	\N	\N	\N	2026-07-09 13:07:58.487352+00	2026-07-09 13:07:58.487363+00	\N
335	1	4PBA03218323	0068970e-c840511c-993c11bd	KIT403264379XKJ	\N	1	\N	\N	\N	2026-07-09 13:07:58.491533+00	2026-07-09 13:07:58.491543+00	\N
336	1	4PBA03286747	20700f90-45b2291c-590c1bdb	KIT403330240XXG	\N	1	\N	\N	\N	2026-07-09 13:07:58.495648+00	2026-07-09 13:07:58.495658+00	\N
337	1	4PBA03295821	30181199-49e2541c-99642ac5	KIT4033389507ZG	\N	1	\N	\N	\N	2026-07-09 13:07:58.499789+00	2026-07-09 13:07:58.4998+00	\N
338	1	4PBA03298108	00a09a8c-c751551c-d934577e	KIT403341154WSB	\N	1	\N	\N	\N	2026-07-09 13:07:58.50397+00	2026-07-09 13:07:58.50398+00	\N
339	1	4PBA03294574	50408c06-46c0081c-d8ae9a16	KIT403337873FZQ	\N	1	\N	\N	\N	2026-07-09 13:07:58.508118+00	2026-07-09 13:07:58.508129+00	\N
340	1	4PBA03299296	30400f05-45e22c1c-59383132	KIT4033422659RD	\N	1	\N	\N	\N	2026-07-09 13:07:58.512299+00	2026-07-09 13:07:58.512309+00	\N
341	1	4PBA03218409	2060890e-00c2151c-1823abd2	KIT403264372QC7	\N	1	\N	\N	\N	2026-07-09 13:07:58.516432+00	2026-07-09 13:07:58.51645+00	\N
342	1	4PBA03298063	10789c91-c751551c-d93cf7e4	KIT403341116DMB	\N	1	\N	\N	\N	2026-07-09 13:07:58.520539+00	2026-07-09 13:07:58.520553+00	\N
343	1	4PBA03286716	4098868f-c191891b-985ab8ef	KIT40333025992Z	\N	1	\N	\N	\N	2026-07-09 13:07:58.524745+00	2026-07-09 13:07:58.524755+00	\N
345	1	4PBA03295814	30881b0e-c751551c-d93c7239	KIT403338953M8Z	\N	1	\N	\N	\N	2026-07-09 13:07:58.533098+00	2026-07-09 13:07:58.533108+00	\N
346	1	4PBA03299309	00401805-45e22c1c-5938216f	KIT403342258BDK	\N	1	\N	\N	\N	2026-07-09 13:07:58.537349+00	2026-07-09 13:07:58.537359+00	\N
348	1	4PBA03294643	20180293-49e2541c-996439b4	KIT403337882HHJ	\N	1	\N	\N	\N	2026-07-09 13:07:58.545702+00	2026-07-09 13:07:58.545713+00	\N
349	1	4PBA03286687	30580e17-4992211c-59242675	KIT403330211QN4	\N	1	\N	\N	\N	2026-07-09 13:07:58.549888+00	2026-07-09 13:07:58.549898+00	\N
351	1	4PBA03298137	50a00d88-c751551c-d934a99b	KIT403341130TRK	\N	1	\N	\N	\N	2026-07-09 13:07:58.558273+00	2026-07-09 13:07:58.558284+00	\N
352	1	4PBA03218404	50681619-c840511c-993c73d9	KIT403264380GGC	\N	1	\N	\N	\N	2026-07-09 13:07:58.562454+00	2026-07-09 13:07:58.562464+00	\N
353	1	4PBA03295773	00889a0a-c751551c-d9385bd9	KIT403338980N7W	\N	1	\N	\N	\N	2026-07-09 13:07:58.566616+00	2026-07-09 13:07:58.566628+00	\N
354	1	4PBA03295713	10b09c00-48e2541c-d9b45a3e	KIT403338967C6K	\N	1	\N	\N	\N	2026-07-09 13:07:58.570844+00	2026-07-09 13:07:58.570855+00	\N
356	1	4PBA03298122	10309d12-c7e13c1c-991c037f	KIT403341156HCS	\N	1	\N	\N	\N	2026-07-09 13:07:58.578663+00	2026-07-09 13:07:58.578669+00	\N
357	1	4PBA03218408	10200685-c840511c-994cb20f	KIT4032643732JD	\N	1	\N	\N	\N	2026-07-09 13:07:58.582161+00	2026-07-09 13:07:58.582168+00	\N
358	1	4PBA03295806	3088879e-0720721b-980e0777	KIT403338960J26	\N	1	\N	\N	\N	2026-07-09 13:07:58.585684+00	2026-07-09 13:07:58.585691+00	\N
360	1	4PBA03286748	1098861e-c191891b-98dad808	KIT403330252BM5	\N	1	\N	\N	\N	2026-07-09 13:07:58.592747+00	2026-07-09 13:07:58.592753+00	\N
362	1	4PBA03298135	10b00623-48e2541c-d938e0ba	KIT403341138CMX	\N	1	\N	\N	\N	2026-07-09 13:07:58.599791+00	2026-07-09 13:07:58.599798+00	\N
364	1	4PBA03286810	00280a85-49e2541c-99dc3b34	KIT403330270XHP	\N	1	\N	\N	\N	2026-07-09 13:07:58.60676+00	2026-07-09 13:07:58.606766+00	\N
365	1	4PBA03298109	20a09f8a-c751551c-d9b44799	KIT403341159KF9	\N	1	\N	\N	\N	2026-07-09 13:07:58.610492+00	2026-07-09 13:07:58.610498+00	\N
366	1	4PBA03339280ZRP	30a01d85-01e16d1b-584e81d6	KIT403381954M45	\N	1	\N	\N	\N	2026-07-09 13:07:58.613957+00	2026-07-09 13:07:58.613963+00	\N
369	1	4PBA03298118	10c8858a-07a1281c-59907270	KIT4033411555D5	\N	1	\N	\N	\N	2026-07-09 13:07:58.624564+00	2026-07-09 13:07:58.624571+00	\N
370	1	4PBA03298132	40809b87-07a1281c-591cd661	KIT403341141HXX	\N	1	\N	\N	\N	2026-07-09 13:07:58.62808+00	2026-07-09 13:07:58.628086+00	\N
371	1	4PBA03295800	30c80e17-4992211c-592444c3	KIT403338959M5G	\N	1	\N	\N	\N	2026-07-09 13:07:58.631588+00	2026-07-09 13:07:58.631595+00	\N
372	1	4PBA03218417	50500a81-45b2291c-18fbf124	KIT403264370SWD	\N	1	\N	\N	\N	2026-07-09 13:07:58.635142+00	2026-07-09 13:07:58.635148+00	\N
373	1	4PBA03299315	10889d86-c751551c-d9380baa	KIT403342255MGQ	\N	1	\N	\N	\N	2026-07-09 13:07:58.638654+00	2026-07-09 13:07:58.63866+00	\N
375	1	4PBA03218414	10b09e85-48e2541c-d9b47a74	KIT4032643636CV	\N	1	\N	\N	\N	2026-07-09 13:07:58.645718+00	2026-07-09 13:07:58.645724+00	\N
376	1	4PBA03299248	10982182-c191891b-98dafae9	KIT403342231K68	\N	1	\N	\N	\N	2026-07-09 13:07:58.64925+00	2026-07-09 13:07:58.649257+00	\N
377	1	4PBA03299292	10b0911b-48e2541c-d9342b95	KIT4033422688NP	\N	1	\N	\N	\N	2026-07-09 13:07:58.652776+00	2026-07-09 13:07:58.652782+00	\N
378	1	4PBA033392768GH	1080900a-48e2541c-d950823e	KIT403381955BZ4	\N	1	\N	\N	\N	2026-07-09 13:07:58.656278+00	2026-07-09 13:07:58.656285+00	\N
380	1	4PBA03298083	40b08521-48e2541c-d9b41bd3	KIT4033411338JX	\N	1	\N	\N	\N	2026-07-09 13:07:58.66329+00	2026-07-09 13:07:58.663297+00	\N
381	1	4PBA03298110	20880f88-c751551c-d9bce1ec	KIT403341160QVN	\N	1	\N	\N	\N	2026-07-09 13:07:58.666959+00	2026-07-09 13:07:58.666968+00	\N
382	1	4PBA03299328	00408d05-45e22c1c-5934fbc5	KIT4033422448QM	\N	1	\N	\N	\N	2026-07-09 13:07:58.670662+00	2026-07-09 13:07:58.670671+00	\N
384	1	4PBA03298066	20b08723-48e2541c-d938c031	KIT403341113M6J	\N	1	\N	\N	\N	2026-07-09 13:07:58.677619+00	2026-07-09 13:07:58.677626+00	\N
385	1	4PBA03286800	10b0900c-48e2541c-d9341b5f	KIT403330272XPR	\N	1	\N	\N	\N	2026-07-09 13:07:58.681037+00	2026-07-09 13:07:58.681043+00	\N
386	1	4PBA03299302	10888585-c751551c-d93c90aa	KIT403342261T7H	\N	1	\N	\N	\N	2026-07-09 13:07:58.684448+00	2026-07-09 13:07:58.684454+00	\N
387	1	4PBA03298138	30a01c15-c751551c-d934bade	KIT4033411345GT	\N	1	\N	\N	\N	2026-07-09 13:07:58.687911+00	2026-07-09 13:07:58.687917+00	\N
388	1	4PBA03294531	40801e89-45b2291c-590c04c9	KIT403337860VDJ	\N	1	\N	\N	\N	2026-07-09 13:07:58.691347+00	2026-07-09 13:07:58.691353+00	\N
389	1	4PBA03218412	20b09582-48e2541c-d9349bc9	KIT403264377DBC	\N	1	\N	\N	\N	2026-07-09 13:07:58.694824+00	2026-07-09 13:07:58.694832+00	\N
390	1	4PBA03286721	50b0990e-48e2541c-d9b42a99	KIT403330197FPR	\N	1	\N	\N	\N	2026-07-09 13:07:58.698331+00	2026-07-09 13:07:58.698337+00	\N
391	1	4PBA03298136	10b08624-48e2541c-d9b41b9a	KIT403341129PQP	\N	1	\N	\N	\N	2026-07-09 13:07:58.701778+00	2026-07-09 13:07:58.701784+00	\N
392	1	4PBA03294579	10a0861c-c751551c-d93448af	KIT403337869N59	\N	1	\N	\N	\N	2026-07-09 13:07:58.705258+00	2026-07-09 13:07:58.705266+00	\N
393	1	4PBA03299291	10b0151b-48e2541c-d9386183	KIT403342260MHQ	\N	1	\N	\N	\N	2026-07-09 13:07:58.708689+00	2026-07-09 13:07:58.708696+00	\N
394	1	4PBA03299312	301802a1-c7e13c1c-99a0a486	KIT4033422549JD	\N	1	\N	\N	\N	2026-07-09 13:07:58.71222+00	2026-07-09 13:07:58.712226+00	\N
395	1	4PBA03299300	40888686-c751551c-d93c608d	KIT403342272V9P	\N	1	\N	\N	\N	2026-07-09 13:07:58.715753+00	2026-07-09 13:07:58.715759+00	\N
396	1	4PBA03286495	20b0880c-48e2541c-d9383064	KIT403330039RZD	\N	1	\N	\N	\N	2026-07-09 13:07:58.719227+00	2026-07-09 13:07:58.719233+00	\N
397	1	4PBA03298021	30881082-c751551c-d9bc412e	KIT403341125HD5	\N	1	\N	\N	\N	2026-07-09 13:07:58.72263+00	2026-07-09 13:07:58.722636+00	\N
398	1	4PBA03299368	20880485-c751551c-d93c31d1	KIT403342282VBH	\N	1	\N	\N	\N	2026-07-09 13:07:58.725987+00	2026-07-09 13:07:58.725993+00	\N
399	1	4PBA03299286	40401f06-45e22c1c-59b8711a	KIT403342273D52	\N	1	\N	\N	\N	2026-07-09 13:07:58.729472+00	2026-07-09 13:07:58.729478+00	\N
400	1	4PBA03293097	20508a92-c751551c-d9c4f33c	KIT403336360GFD	SL-DF-9533847-27009-65	1	\N	\N	\N	2026-07-09 13:07:58.732895+00	2026-07-09 13:07:58.732901+00	\N
401	1	4PBA03295774	00888e0a-c751551c-d9b8fbc0	KIT403338982WPJ	\N	1	\N	\N	\N	2026-07-09 13:07:58.736301+00	2026-07-09 13:07:58.736307+00	\N
403	1	4PBA03295762	50980b8f-c191891b-985a9992	KIT403338988MMP	\N	1	\N	\N	\N	2026-07-09 13:07:58.981501+00	2026-07-09 13:07:58.98151+00	\N
404	1	4PBA03218425	40b01482-48e2541c-d938e19d	KIT403264366PMF	\N	1	\N	\N	\N	2026-07-09 13:07:58.985244+00	2026-07-09 13:07:58.985252+00	\N
405	1	4PBA03299360	20b0101c-48e2541c-d9385159	KIT403342280GMN	SL-DF-14114063-96802-1	1	\N	\N	\N	2026-07-09 13:07:58.988937+00	2026-07-09 13:07:58.988945+00	\N
406	1	4PBA03299298	40789c8b-07a1281c-591caa65	KIT403342271C2C	\N	1	\N	\N	\N	2026-07-09 13:07:58.992757+00	2026-07-09 13:07:58.992767+00	\N
408	1	4PBA03295750	2098871c-c191891b-985ac934	KIT403338969X85	\N	1	\N	\N	\N	2026-07-09 13:07:59.00061+00	2026-07-09 13:07:59.00062+00	\N
409	1	4PBA03298125	00a0978b-c751551c-d9b45731	KIT403341140B59	\N	1	\N	\N	\N	2026-07-09 13:07:59.00462+00	2026-07-09 13:07:59.00463+00	\N
410	1	4PBA03295781	30b00e00-48e2541c-d9b8601f	KIT403338966SGM	\N	1	\N	\N	\N	2026-07-09 13:07:59.008689+00	2026-07-09 13:07:59.008699+00	\N
411	1	4PBA03299318	20201a13-49e2541c-99e064e3	KIT403342256RGZ	\N	1	\N	\N	\N	2026-07-09 13:07:59.012626+00	2026-07-09 13:07:59.012636+00	\N
414	1	4PBA03286742	50708297-45e22c1c-59acc39d	KIT403330251ZMN	\N	1	\N	\N	\N	2026-07-09 13:07:59.024691+00	2026-07-09 13:07:59.024702+00	\N
415	1	4PBA03295798	20289f05-45e22c1c-59389bce	KIT4033389738R4	\N	1	\N	\N	\N	2026-07-09 13:07:59.028705+00	2026-07-09 13:07:59.028716+00	\N
416	1	4PBA03286754	30281b82-49e2541c-99e05003	KIT403330246MWC	\N	1	\N	\N	\N	2026-07-09 13:07:59.03274+00	2026-07-09 13:07:59.03275+00	\N
417	1	4PBA03295801	00980d9a-c191891b-98da2975	KIT403338972XWQ	\N	1	\N	\N	\N	2026-07-09 13:07:59.036741+00	2026-07-09 13:07:59.036751+00	\N
420	1	4PBA03286794	30309586-01c2151c-18530a0d	KIT403330274RVX	\N	1	\N	\N	\N	2026-07-09 13:07:59.048786+00	2026-07-09 13:07:59.048797+00	\N
421	1	4PBA03299313	20209f05-c7e13c1c-991c2b0f	KIT4033422358P2	\N	1	\N	\N	\N	2026-07-09 13:07:59.052827+00	2026-07-09 13:07:59.052837+00	\N
422	1	4PBA03295759	40989189-01e16d1b-584e03b4	KIT4033389767VP	\N	1	\N	\N	\N	2026-07-09 13:07:59.056849+00	2026-07-09 13:07:59.056859+00	\N
423	1	4PBA03299329	10408405-45e22c1c-5938e084	KIT403342243W27	\N	1	\N	\N	\N	2026-07-09 13:07:59.062684+00	2026-07-09 13:07:59.062694+00	\N
424	1	4PBA03294577	203002a5-c7e13c1c-991c3538	KIT403337871JVC	\N	1	\N	\N	\N	2026-07-09 13:07:59.066723+00	2026-07-09 13:07:59.066734+00	\N
425	1	4PBA03293096	00380b93-45e22c1c-59b81442	KIT403336363RPP	SL-DF-9534331-87025-58	1	\N	\N	\N	2026-07-09 13:07:59.070757+00	2026-07-09 13:07:59.070768+00	\N
427	1	4PBA03295782	30b08981-48e2541c-d9b4ab66	KIT403338958HB9	\N	1	\N	\N	\N	2026-07-09 13:07:59.078782+00	2026-07-09 13:07:59.078793+00	\N
428	1	4PBA03298120	3090051a-03c01c1c-18df200a	KIT40334115395W	\N	1	\N	\N	\N	2026-07-09 13:07:59.082814+00	2026-07-09 13:07:59.082824+00	\N
429	1	4PBA03299305	5078179b-c751551c-d93c192f	KIT403342263X78	\N	1	\N	\N	\N	2026-07-09 13:07:59.086785+00	2026-07-09 13:07:59.086795+00	\N
493	1	4PBA03298115	40b08523-48e2541c-d9b43b1f	KIT403341161GPD	\N	1	\N	\N	\N	2026-07-09 13:07:59.353229+00	2026-07-09 13:07:59.35324+00	\N
430	1	4PBA03292976	10989d0c-45e22c1c-59241964	KIT403336372TK2	SL-DF-10022451-65479-2	1	\N	\N	\N	2026-07-09 13:07:59.090822+00	2026-07-09 13:07:59.090832+00	\N
431	1	4PBA03295805	30a0030f-45e22c1c-59a4061b	KIT403338951GH7	\N	1	\N	\N	\N	2026-07-09 13:07:59.094881+00	2026-07-09 13:07:59.094891+00	\N
432	1	4PBA03295792	3058101e-c751551c-d94401ae	KIT403338975H4X	\N	1	\N	\N	\N	2026-07-09 13:07:59.098887+00	2026-07-09 13:07:59.098898+00	\N
433	1	4PBA03299297	20209f0c-c7e13c1c-991c0b57	KIT403342264X6J	\N	1	\N	\N	\N	2026-07-09 13:07:59.102989+00	2026-07-09 13:07:59.103+00	\N
435	1	4PBA03298074	2090051c-03c01c1c-18df3032	KIT403341114MM2	\N	1	\N	\N	\N	2026-07-09 13:07:59.11093+00	2026-07-09 13:07:59.11094+00	\N
436	1	4PBA03295749	10989c0f-c191891b-98da9731	KIT403338964ZKW	\N	1	\N	\N	\N	2026-07-09 13:07:59.114913+00	2026-07-09 13:07:59.114924+00	\N
437	1	4PBA03298124	5030180f-c7e13c1c-991c7648	KIT403341135SJN	\N	1	\N	\N	\N	2026-07-09 13:07:59.118935+00	2026-07-09 13:07:59.118945+00	\N
438	1	4PBA03295790	40989b88-01e16d1b-58cea225	KIT403338984NN4	\N	1	\N	\N	\N	2026-07-09 13:07:59.122935+00	2026-07-09 13:07:59.122945+00	\N
439	1	4PBA03299310	40409006-45e22c1c-59345ba3	KIT403342252X67	\N	1	\N	\N	\N	2026-07-09 13:07:59.126923+00	2026-07-09 13:07:59.126934+00	\N
440	1	4PBA03286734	10580722-4992211c-59a405c6	KIT4033302329RP	\N	1	\N	\N	\N	2026-07-09 13:07:59.130923+00	2026-07-09 13:07:59.130933+00	\N
443	1	4PBA03299301	10880685-c751551c-d9bc8002	KIT403342250S6Q	\N	1	\N	\N	\N	2026-07-09 13:07:59.144591+00	2026-07-09 13:07:59.144602+00	\N
444	1	4PBA03298133	00780d8b-07a1281c-5920a0cb	KIT4033411446FK	\N	1	\N	\N	\N	2026-07-09 13:07:59.148566+00	2026-07-09 13:07:59.148577+00	\N
445	1	4PBA03299289	50900d1a-03c01c1c-18df200a	KIT4033422666CN	\N	1	\N	\N	\N	2026-07-09 13:07:59.152584+00	2026-07-09 13:07:59.152595+00	\N
446	1	4PBA03294605	30181c93-49e2541c-99e4caec	KIT403337863TC8	\N	1	\N	\N	\N	2026-07-09 13:07:59.156571+00	2026-07-09 13:07:59.156582+00	\N
447	1	4PBA03218420	10201e84-c840511c-99ccd301	KIT403264369MMB	\N	1	\N	\N	\N	2026-07-09 13:07:59.160606+00	2026-07-09 13:07:59.160616+00	\N
448	1	4PBA03298059	50880107-c751551c-d9bc504d	KIT403341118Z8P	\N	1	\N	\N	\N	2026-07-09 13:07:59.164567+00	2026-07-09 13:07:59.164578+00	\N
449	1	4PBA03299306	50b0171b-48e2541c-d93811d9	KIT403342242SCC	\N	1	\N	\N	\N	2026-07-09 13:07:59.168561+00	2026-07-09 13:07:59.168571+00	\N
451	1	4PBA03294647	20b00f02-48e2541c-d938d150	KIT4033378797CR	\N	1	\N	\N	\N	2026-07-09 13:07:59.176569+00	2026-07-09 13:07:59.17658+00	\N
452	1	4PBA03298121	4090121a-03c01c1c-18df8042	KIT403341152HFT	\N	1	\N	\N	\N	2026-07-09 13:07:59.180546+00	2026-07-09 13:07:59.180556+00	\N
453	1	4PBA03286735	50a88d9e-48e2541c-d938c45d	KIT403330255BBM	\N	1	\N	\N	\N	2026-07-09 13:07:59.184554+00	2026-07-09 13:07:59.184565+00	\N
454	1	4PBA03294661	50981699-c751551c-d9b8a188	KIT403337883C2G	\N	1	\N	\N	\N	2026-07-09 13:07:59.188861+00	2026-07-09 13:07:59.188876+00	\N
455	1	4PBA03295406	30880408-c751551c-d93c6185	KIT403338601CTS	SL-DF-13992360-16671-10	1	\N	\N	\N	2026-07-09 13:07:59.193312+00	2026-07-09 13:07:59.193327+00	\N
456	1	4PBA03295731	1090089c-45e22c1c-59a8d345	KIT403338949W5K	\N	1	\N	\N	\N	2026-07-09 13:07:59.19773+00	2026-07-09 13:07:59.197745+00	\N
457	1	4PBA03218468	10b02181-48e2541c-d9b86106	KIT4032643824FX	\N	1	\N	\N	\N	2026-07-09 13:07:59.202062+00	2026-07-09 13:07:59.202073+00	\N
458	1	4PBA03299308	10b08f1c-48e2541c-d9348b73	KIT403342245QKZ	\N	1	\N	\N	\N	2026-07-09 13:07:59.206323+00	2026-07-09 13:07:59.206334+00	\N
459	1	4PBA03299288	50901716-03c01c1c-185fb114	KIT403342259HRZ	\N	1	\N	\N	\N	2026-07-09 13:07:59.210573+00	2026-07-09 13:07:59.210583+00	\N
460	1	4PBA03298070	2008028a-01c2151c-18db57b1	KIT403341149P2K	\N	1	\N	\N	\N	2026-07-09 13:07:59.214812+00	2026-07-09 13:07:59.214823+00	\N
461	1	4PBA03286751	30281c13-05220e1c-18a753c1	KIT403330253NC4	\N	1	\N	\N	\N	2026-07-09 13:07:59.21944+00	2026-07-09 13:07:59.219451+00	\N
462	1	4PBA03299232	50a01609-c191891b-985a8518	KIT40334223449P	\N	1	\N	\N	\N	2026-07-09 13:07:59.223653+00	2026-07-09 13:07:59.223664+00	\N
463	1	4PBA03286743	20b08a0b-48e2541c-d9b4ab89	KIT403330248M28	\N	1	\N	\N	\N	2026-07-09 13:07:59.227883+00	2026-07-09 13:07:59.227894+00	\N
464	1	4PBA03299320	30208812-49e2541c-996053ab	KIT403342253N8F	\N	1	\N	\N	\N	2026-07-09 13:07:59.23214+00	2026-07-09 13:07:59.232151+00	\N
465	1	4PBA03295803	201888a2-c7e13c1c-99a004a4	KIT403338978NDC	\N	1	\N	\N	\N	2026-07-09 13:07:59.236374+00	2026-07-09 13:07:59.236385+00	\N
466	1	4PBA03294607	30981188-01e16d1b-584e050e	KIT403337870TFD	\N	1	\N	\N	\N	2026-07-09 13:07:59.240548+00	2026-07-09 13:07:59.240559+00	\N
467	1	4PBA03286740	5020009e-07a1281c-599c3498	KIT403330256TGD	\N	1	\N	\N	\N	2026-07-09 13:07:59.244852+00	2026-07-09 13:07:59.244863+00	\N
468	1	4PBA03298062	20c89602-07a1281c-5990e1bd	KIT403341121C4X	\N	1	\N	\N	\N	2026-07-09 13:07:59.249067+00	2026-07-09 13:07:59.249078+00	\N
470	1	4PBA03299303	00789899-c751551c-d93cd7d4	KIT40334224749P	\N	1	\N	\N	\N	2026-07-09 13:07:59.257445+00	2026-07-09 13:07:59.257456+00	\N
471	1	4PBA03298114	00a801a4-48e2541c-d93815c0	KIT4033411508RZ	\N	1	\N	\N	\N	2026-07-09 13:07:59.261545+00	2026-07-09 13:07:59.261556+00	\N
472	1	4PBA03294599	00981797-c751551c-d9b80159	KIT403337859QPG	\N	1	\N	\N	\N	2026-07-09 13:07:59.26561+00	2026-07-09 13:07:59.26562+00	\N
473	1	4PBA03286772	30388821-45e22c1c-5938c492	KIT403330226D9G	\N	1	\N	\N	\N	2026-07-09 13:07:59.269662+00	2026-07-09 13:07:59.269673+00	\N
474	1	4PBA03298071	20200382-49e2541c-99e0336b	KIT403341112CRT	\N	1	\N	\N	\N	2026-07-09 13:07:59.273948+00	2026-07-09 13:07:59.273959+00	\N
475	1	4PBA03295758	00280003-45e22c1c-593c9067	KIT403338987H55	\N	1	\N	\N	\N	2026-07-09 13:07:59.278126+00	2026-07-09 13:07:59.278136+00	\N
476	1	4PBA03298142	40908617-03c01c1c-18dbca2d	KIT403341126THV	\N	1	\N	\N	\N	2026-07-09 13:07:59.282203+00	2026-07-09 13:07:59.282213+00	\N
477	1	4PBA03295779	4098208a-01e16d1b-58ce2561	KIT403338985KJ9	\N	1	\N	\N	\N	2026-07-09 13:07:59.28625+00	2026-07-09 13:07:59.28626+00	\N
478	1	4PBA03299242	0028188f-01c2151c-18d784dc	KIT40334225167X	\N	1	\N	\N	\N	2026-07-09 13:07:59.290272+00	2026-07-09 13:07:59.290283+00	\N
483	1	4PBA03298134	30b00221-48e2541c-d938d0be	KIT403341139RT8	\N	1	\N	\N	\N	2026-07-09 13:07:59.31104+00	2026-07-09 13:07:59.31105+00	\N
484	1	4PBA03299251	10908f9a-03c01c1c-18db8a58	KIT4033422309MC	\N	1	\N	\N	\N	2026-07-09 13:07:59.315248+00	2026-07-09 13:07:59.315258+00	\N
485	1	4PBA03298072	50208c81-49e2541c-99e0e2b5	KIT403341110XWC	\N	1	\N	\N	\N	2026-07-09 13:07:59.319503+00	2026-07-09 13:07:59.319513+00	\N
486	1	4PBA03299336	40a80709-07a1281c-5914b95f	KIT403342237CJK	\N	1	\N	\N	\N	2026-07-09 13:07:59.323751+00	2026-07-09 13:07:59.323761+00	\N
487	1	4PBA03295734	40888509-c751551c-d93cc04e	KIT403338961ZBF	\N	1	\N	\N	\N	2026-07-09 13:07:59.327918+00	2026-07-09 13:07:59.327929+00	\N
488	1	4PBA03286767	20701b14-c751551c-d9c0118b	KIT4033302282C8	\N	1	\N	\N	\N	2026-07-09 13:07:59.332174+00	2026-07-09 13:07:59.332185+00	\N
489	1	4PBA03298060	30881107-c751551c-d9bc4206	KIT403341122TQD	\N	1	\N	\N	\N	2026-07-09 13:07:59.336354+00	2026-07-09 13:07:59.336365+00	\N
490	1	4PBA03295795	40b08681-48e2541c-d9b46b55	KIT403338979KVX	\N	1	\N	\N	\N	2026-07-09 13:07:59.3406+00	2026-07-09 13:07:59.340611+00	\N
491	1	4PBA03299295	00409705-45e22c1c-59b4aa1f	KIT4033422705SJ	\N	1	\N	\N	\N	2026-07-09 13:07:59.34479+00	2026-07-09 13:07:59.3448+00	\N
492	1	4PBA03286718	30a0028e-01e16d1b-58cacbd5	KIT4033302419Z5	\N	1	\N	\N	\N	2026-07-09 13:07:59.348982+00	2026-07-09 13:07:59.348993+00	\N
494	1	4PBA03299365	30780399-c751551c-d9bc0832	KIT403342283746	\N	1	\N	\N	\N	2026-07-09 13:07:59.357401+00	2026-07-09 13:07:59.357412+00	\N
498	1	4PBA03286818	20680392-c751551c-d9c0343c	KIT403330264Z9C	\N	1	\N	\N	\N	2026-07-09 13:07:59.374415+00	2026-07-09 13:07:59.374425+00	\N
499	1	4PBA03299314	40209d0f-c7e13c1c-991c3b9d	KIT403342248PHZ	\N	1	\N	\N	\N	2026-07-09 13:07:59.378638+00	2026-07-09 13:07:59.378649+00	\N
501	1	4PBA03295778	50980088-01e16d1b-58cee34d	KIT4033389779FN	\N	1	\N	\N	\N	2026-07-09 13:07:59.387098+00	2026-07-09 13:07:59.387109+00	\N
502	1	4PBA03295789	30a8899f-48e2541c-d9b8a4d5	KIT4033389818Z7	\N	1	\N	\N	\N	2026-07-09 13:07:59.644686+00	2026-07-09 13:07:59.644699+00	\N
503	1	4PBA03286816	00689892-c751551c-d9c08282	KIT403330263TDJ	\N	1	\N	\N	\N	2026-07-09 13:07:59.656559+00	2026-07-09 13:07:59.656567+00	\N
504	1	4PBA03286763	1098121e-c191891b-98da3946	KIT40333024356D	\N	1	\N	\N	\N	2026-07-09 13:07:59.660191+00	2026-07-09 13:07:59.660197+00	\N
505	1	4PBA03299322	50908218-03c01c1c-18dbcab1	KIT403342236895	\N	1	\N	\N	\N	2026-07-09 13:07:59.663798+00	2026-07-09 13:07:59.663806+00	\N
509	1	4PBA03295797	50289a05-45e22c1c-59381b8c	KIT403338971C86	\N	1	\N	\N	\N	2026-07-09 13:07:59.678004+00	2026-07-09 13:07:59.678012+00	\N
510	1	4PBA03286738	00388e21-45e22c1c-59383357	KIT4033302574P8	\N	1	\N	\N	\N	2026-07-09 13:07:59.681495+00	2026-07-09 13:07:59.681502+00	\N
511	1	4PBA03286753	40c80689-8610251b-d839085e	KIT403330237JX6	\N	1	\N	\N	\N	2026-07-09 13:07:59.68508+00	2026-07-09 13:07:59.685088+00	\N
512	1	4PBA03286784	10c01513-c751551c-d9b0e5a8	KIT403330273B74	\N	1	\N	\N	\N	2026-07-09 13:07:59.688638+00	2026-07-09 13:07:59.688646+00	\N
513	1	4PBA03295824	50888b8e-0720721b-988e66da	KIT403338952HK8	\N	1	\N	\N	\N	2026-07-09 13:07:59.692273+00	2026-07-09 13:07:59.692281+00	\N
514	1	4PBA03299307	20b0941b-48e2541c-d9345b1f	KIT403342262TDF	\N	1	\N	\N	\N	2026-07-09 13:07:59.695861+00	2026-07-09 13:07:59.695869+00	\N
515	1	4PBA03299359	30201d12-49e2541c-9960b506	KIT403342276449	\N	1	\N	\N	\N	2026-07-09 13:07:59.699512+00	2026-07-09 13:07:59.69952+00	\N
516	1	4PBA03286518	10289103-49e2541c-995c6ae2	KIT4033300424NX	\N	1	\N	\N	\N	2026-07-09 13:07:59.703334+00	2026-07-09 13:07:59.703341+00	\N
517	1	4PBA03298130	20880282-c751551c-d9bc9086	KIT403341143B6K	\N	1	\N	\N	\N	2026-07-09 13:07:59.70699+00	2026-07-09 13:07:59.706998+00	\N
518	1	4PBA03286744	20b0040c-48e2541c-d9b82031	KIT403330238TKM	\N	1	\N	\N	\N	2026-07-09 13:07:59.710604+00	2026-07-09 13:07:59.710612+00	\N
519	1	4PBA03298139	30a08788-c751551c-d9b4780a	KIT403341132G6G	\N	1	\N	\N	\N	2026-07-09 13:07:59.714296+00	2026-07-09 13:07:59.714304+00	\N
520	1	4PBA03286807	00701896-45e22c1c-59aca5e5	KIT403330267FFF	\N	1	\N	\N	\N	2026-07-09 13:07:59.717856+00	2026-07-09 13:07:59.717863+00	\N
521	1	4PBA03299304	3078119b-c751551c-d9bc79b5	KIT40334226786K	\N	1	\N	\N	\N	2026-07-09 13:07:59.721488+00	2026-07-09 13:07:59.721496+00	\N
522	1	4PBA03218407	3018a188-c840511c-99ccc482	KIT403264376PCF	\N	1	\N	\N	\N	2026-07-09 13:07:59.72509+00	2026-07-09 13:07:59.725098+00	\N
523	1	4PBA03286519	30288902-49e2541c-995c1b80	KIT403330036GCR	\N	1	\N	\N	\N	2026-07-09 13:07:59.728666+00	2026-07-09 13:07:59.728674+00	\N
524	1	4PBA03295785	50588c20-c751551c-d940bb53	KIT4033389558DT	\N	1	\N	\N	\N	2026-07-09 13:07:59.732266+00	2026-07-09 13:07:59.732273+00	\N
525	1	4PBA03299247	0020810d-c7e13c1c-9920d0ae	KIT403342233HFS	\N	1	\N	\N	\N	2026-07-09 13:07:59.735812+00	2026-07-09 13:07:59.735819+00	\N
529	1	4PBA03295796	00288104-45e22c1c-593c503a	KIT403338970NVC	\N	1	\N	\N	\N	2026-07-09 13:07:59.750092+00	2026-07-09 13:07:59.7501+00	\N
530	1	4PBA03286697	20a09611-c191891b-985a4389	KIT403330244XPM	\N	1	\N	\N	\N	2026-07-09 13:07:59.753651+00	2026-07-09 13:07:59.753659+00	\N
531	1	4PBA03297980	2078038c-07a1281c-5920f00c	KIT403341117NS2	\N	1	\N	\N	\N	2026-07-09 13:07:59.757191+00	2026-07-09 13:07:59.757198+00	\N
534	1	4PBA03295719	00380b03-4992211c-59a82950	KIT403338986Z82	\N	1	\N	\N	\N	2026-07-09 13:07:59.767924+00	2026-07-09 13:07:59.767932+00	\N
535	1	4PBA03299282	20c89315-07a1281c-59106221	KIT403342269FQ6	\N	1	\N	\N	\N	2026-07-09 13:07:59.771475+00	2026-07-09 13:07:59.771483+00	\N
536	1	4PBA03299331	00b0811c-48e2541c-d9b41b6b	KIT403342240KD9	\N	1	\N	\N	\N	2026-07-09 13:07:59.775042+00	2026-07-09 13:07:59.775049+00	\N
537	1	4PBA03295811	30889408-c751551c-d9b81b5f	KIT403338963XB9	\N	1	\N	\N	\N	2026-07-09 13:07:59.778602+00	2026-07-09 13:07:59.77861+00	\N
538	1	4PBA03295770	4090831a-03c01c1c-185fb00c	KIT403338983KNN	\N	1	\N	\N	\N	2026-07-09 13:07:59.782211+00	2026-07-09 13:07:59.782219+00	\N
539	1	4PBA03293076	20500292-c751551c-d9442446	KIT403336381T4J	SL-DF-9534483-90843-68	1	\N	\N	\N	2026-07-09 13:07:59.785791+00	2026-07-09 13:07:59.785798+00	\N
540	1	4PBA03298054	30900217-03c01c1c-185fe065	KIT403341124F78	\N	1	\N	\N	\N	2026-07-09 13:07:59.789423+00	2026-07-09 13:07:59.789431+00	\N
541	1	4PBA03295786	20200e13-84c0501c-d9a89908	KIT4033389746DW	\N	1	\N	\N	\N	2026-07-09 13:07:59.793432+00	2026-07-09 13:07:59.793442+00	\N
542	1	4PBA033314132WV	50608b02-00c2151c-18a3aab3	KIT403374400R94	\N	1	\N	\N	\N	2026-07-09 13:07:59.797519+00	2026-07-09 13:07:59.797529+00	\N
545	1	4PBA03298127	50a08288-c751551c-d934b822	KIT403341142VR8	\N	1	\N	\N	\N	2026-07-09 13:07:59.809702+00	2026-07-09 13:07:59.809712+00	\N
546	1	4PBA03295804	30300f0b-c7e13c1c-999c654f	KIT403338962MG8	\N	1	\N	\N	\N	2026-07-09 13:07:59.813757+00	2026-07-09 13:07:59.813767+00	\N
547	1	4PBA03286719	00b0180a-48e2541c-d938a165	KIT403330265CKK	\N	1	\N	\N	\N	2026-07-09 13:07:59.817782+00	2026-07-09 13:07:59.817792+00	\N
548	1	4PBA03286757	50a09711-c191891b-98da7257	KIT403330245RS7	\N	1	\N	\N	\N	2026-07-09 13:07:59.821874+00	2026-07-09 13:07:59.821884+00	\N
549	1	4PBA03218403	50681617-c840511c-993c9305	KIT403264375GC2	\N	1	\N	\N	\N	2026-07-09 13:07:59.825917+00	2026-07-09 13:07:59.825927+00	\N
550	1	4PBA03299324	1078848b-07a1281c-599c8b6c	KIT403342239VJC	\N	1	\N	\N	\N	2026-07-09 13:07:59.829949+00	2026-07-09 13:07:59.829959+00	\N
552	1	4PBA03298116	40800607-07a1281c-599c9781	KIT40334115748S	\N	1	\N	\N	\N	2026-07-09 13:07:59.838136+00	2026-07-09 13:07:59.838146+00	\N
553	1	4PBA03286645	20701a13-c751551c-d9c09109	KIT403330260K8D	\N	1	\N	\N	\N	2026-07-09 13:07:59.842174+00	2026-07-09 13:07:59.842184+00	\N
554	1	4PBA03299325	30780498-c751551c-d9bc5853	KIT403342241JGJ	\N	1	\N	\N	\N	2026-07-09 13:07:59.846233+00	2026-07-09 13:07:59.846243+00	\N
555	1	4PBA03286698	40289c04-49e2541c-99dc0963	KIT403330212XNP	\N	1	\N	\N	\N	2026-07-09 13:07:59.850212+00	2026-07-09 13:07:59.850222+00	\N
558	1	4PBA03286749	50c00a12-c751551c-d9b0343c	KIT403330247682	\N	1	\N	\N	\N	2026-07-09 13:07:59.862464+00	2026-07-09 13:07:59.862474+00	\N
559	1	4PBA03298068	1008858a-01c2151c-185b274d	KIT403341115RH6	\N	1	\N	\N	\N	2026-07-09 13:07:59.86653+00	2026-07-09 13:07:59.86654+00	\N
560	1	4PBA03218291	40b89e06-82a13d1c-99287a20	KIT4032643684ZP	\N	1	\N	\N	\N	2026-07-09 13:07:59.870543+00	2026-07-09 13:07:59.870553+00	\N
561	1	4PBA03286762	30701b92-45b2291c-598c5b57	KIT403330231TQD	\N	1	\N	\N	\N	2026-07-09 13:07:59.87459+00	2026-07-09 13:07:59.8746+00	\N
562	1	4PBA03298126	30a01d12-c751551c-d9b44a9c	KIT403341148RDV	\N	1	\N	\N	\N	2026-07-09 13:07:59.878663+00	2026-07-09 13:07:59.878673+00	\N
563	1	4PBA03298129	50889982-c751551c-d9380baa	KIT403341131GDN	\N	1	\N	\N	\N	2026-07-09 13:07:59.882653+00	2026-07-09 13:07:59.882663+00	\N
564	1	4PBA03295787	00c08b16-c751551c-d9b0139d	KIT403338957K8R	\N	1	\N	\N	\N	2026-07-09 13:07:59.886682+00	2026-07-09 13:07:59.886692+00	\N
565	1	4PBA03286726	00089a8e-01c2151c-18db15b6	KIT4033301932QG	SL-DF-10309059-89328-13	1	\N	\N	\N	2026-07-09 13:07:59.890725+00	2026-07-09 13:07:59.890734+00	\N
567	1	4PBA03295818	50b08c81-48e2541c-d934db1e	KIT403338954MGS	\N	1	\N	\N	\N	2026-07-09 13:07:59.89882+00	2026-07-09 13:07:59.89883+00	\N
568	1	4PBA03298112	20888a82-c751551c-d93c806d	KIT403341158B2Q	\N	1	\N	\N	\N	2026-07-09 13:07:59.902832+00	2026-07-09 13:07:59.902843+00	\N
569	1	4PBA03294544	00b01702-48e2541c-d938d150	KIT403337867PDG	SL-6146404-78460-75	1	\N	\N	\N	2026-07-09 13:07:59.906853+00	2026-07-09 13:07:59.906863+00	\N
570	1	4PBA03286708	50280a10-05220e1c-1827e27d	KIT403330239C9C	\N	1	\N	\N	\N	2026-07-09 13:07:59.910897+00	2026-07-09 13:07:59.910907+00	\N
571	1	4PBA03286557	00c81684-4992211c-5924a49b	KIT403330083JX5	\N	1	\N	\N	\N	2026-07-09 13:07:59.914874+00	2026-07-09 13:07:59.914884+00	\N
572	1	4PBA03295832	20289f04-45e22c1c-5938ab66	KIT4033389489PJ	\N	1	\N	\N	\N	2026-07-09 13:07:59.918988+00	2026-07-09 13:07:59.918999+00	\N
573	1	4PBA03293087	00908105-03c01c1c-18db1b30	KIT403336375PHT	SL-DF-11064393-71900-0	1	\N	\N	\N	2026-07-09 13:07:59.923076+00	2026-07-09 13:07:59.923087+00	\N
574	1	4PBA03298123	30300510-c7e13c1c-999c1575	KIT403341146MTC	\N	1	\N	\N	\N	2026-07-09 13:07:59.927128+00	2026-07-09 13:07:59.927139+00	\N
576	1	4PBA03298064	40808307-07a1281c-599c277c	KIT4033411206WC	\N	1	\N	\N	\N	2026-07-09 13:07:59.935219+00	2026-07-09 13:07:59.93523+00	\N
577	1	4PBA03218419	50200b0f-c840511c-99cc7279	KIT4032643676CH	\N	1	\N	\N	\N	2026-07-09 13:07:59.939273+00	2026-07-09 13:07:59.939283+00	\N
579	1	4PBA03218406	50201686-c840511c-994c538d	KIT403264378RZJ	\N	1	\N	\N	\N	2026-07-09 13:07:59.94741+00	2026-07-09 13:07:59.947421+00	\N
580	1	4PBA03286777	20b0930c-48e2541c-d9b40b94	KIT40333022574Q	\N	1	\N	\N	\N	2026-07-09 13:07:59.951448+00	2026-07-09 13:07:59.951458+00	\N
582	1	4PBA03299274	40b0061a-48e2541c-d938c066	KIT403342275KB7	\N	1	\N	\N	\N	2026-07-09 13:07:59.959478+00	2026-07-09 13:07:59.959488+00	\N
583	1	4PBA03298128	40888587-c751551c-d93c80a6	KIT403341147PBQ	\N	1	\N	\N	\N	2026-07-09 13:07:59.963504+00	2026-07-09 13:07:59.963514+00	\N
584	1	4PBA03295777	20a09612-c751551c-d9b467ea	KIT403338965GMW	\N	1	\N	\N	\N	2026-07-09 13:07:59.967498+00	2026-07-09 13:07:59.967508+00	\N
585	1	4PBA03286704	00689794-c751551c-d9404370	KIT4033302549MQ	\N	1	\N	\N	\N	2026-07-09 13:07:59.97153+00	2026-07-09 13:07:59.971544+00	\N
586	1	4PBA03298104	2090101c-03c01c1c-185ff1dc	KIT403341151229	\N	1	\N	\N	\N	2026-07-09 13:07:59.975538+00	2026-07-09 13:07:59.975549+00	\N
587	1	4PBA03298131	50808d88-07a1281c-599c5668	KIT403341137B4X	\N	1	\N	\N	\N	2026-07-09 13:07:59.982464+00	2026-07-09 13:07:59.982474+00	\N
588	1	4PBA03298143	40900617-03c01c1c-185fe065	KIT403341127VZM	\N	1	\N	\N	\N	2026-07-09 13:07:59.986556+00	2026-07-09 13:07:59.986567+00	\N
589	1	4PBA03286745	10b01f0a-48e2541c-d9b801c5	KIT403330249HGP	\N	1	\N	\N	\N	2026-07-09 13:07:59.990659+00	2026-07-09 13:07:59.99067+00	\N
590	1	4PBA03295765	30900ea0-45e22c1c-59289419	KIT403338968HZ9	\N	1	\N	\N	\N	2026-07-09 13:07:59.994734+00	2026-07-09 13:07:59.994745+00	\N
591	1	4PBA03286515	20c88917-4992211c-59241383	KIT403330040SM4	\N	1	\N	\N	\N	2026-07-09 13:07:59.998845+00	2026-07-09 13:07:59.998855+00	\N
592	1	4PBA03218427	10881512-05e1311c-5964379b	KIT403264371X6Q	\N	1	\N	\N	\N	2026-07-09 13:08:00.003452+00	2026-07-09 13:08:00.003462+00	\N
593	1	4PBA03286809	10289d85-49e2541c-99dc19de	KIT403330268J6K	\N	1	\N	\N	\N	2026-07-09 13:08:00.007366+00	2026-07-09 13:08:00.007373+00	\N
594	1	4PBA03298117	00c80b9c-07a1281c-5910c371	KIT403341145QCD	\N	1	\N	\N	\N	2026-07-09 13:08:00.011095+00	2026-07-09 13:08:00.011103+00	\N
595	1	4PBA03298065	30b01021-48e2541c-d93841e5	KIT403341119WJ9	\N	1	\N	\N	\N	2026-07-09 13:08:00.014908+00	2026-07-09 13:08:00.014915+00	\N
596	1	4PBA03299241	00408c05-45e22c1c-59347b27	KIT403342232XZN	\N	1	\N	\N	\N	2026-07-09 13:08:00.018666+00	2026-07-09 13:08:00.018673+00	\N
597	1	4PBA03299354	30409406-45e22c1c-59345ba3	KIT4033422842VP	\N	1	\N	\N	\N	2026-07-09 13:08:00.022353+00	2026-07-09 13:08:00.02236+00	\N
599	1	4PBA03295810	1098861d-c191891b-98dac874	KIT403338956PGW	\N	1	\N	\N	\N	2026-07-09 13:08:00.029926+00	2026-07-09 13:08:00.029934+00	\N
600	1	4PBA03299299	0020180b-c7e13c1c-99a0519e	KIT403342257M5M	\N	1	\N	\N	\N	2026-07-09 13:08:00.033599+00	2026-07-09 13:08:00.033606+00	\N
601	1	4PBA03298113	10a884a2-48e2541c-d9b8d42e	KIT403341162X2X	\N	1	\N	\N	\N	2026-07-09 13:08:00.037274+00	2026-07-09 13:08:00.037281+00	\N
602	1	4PBA03286770	50380b21-45e22c1c-59b8d4a2	KIT403330224QVP	\N	1	\N	\N	\N	2026-07-09 13:08:00.244857+00	2026-07-09 13:08:00.244868+00	\N
603	1	4PBA03286801	30b01009-48e2541c-d938b101	KIT403330271NJ8	\N	1	\N	\N	\N	2026-07-09 13:08:00.256748+00	2026-07-09 13:08:00.256755+00	\N
604	1	4PBA03286769	50681893-c751551c-d9401537	KIT403330234DBV	SL-DF-13436081-14431-95	1	\N	\N	\N	2026-07-09 13:08:00.260282+00	2026-07-09 13:08:00.260288+00	\N
605	1	4PBA03286671	00788b9c-00c2151c-181f8854	KIT403330216952	\N	1	\N	\N	\N	2026-07-09 13:08:00.263733+00	2026-07-09 13:08:00.263739+00	\N
607	1	4PBA03298073	50208281-49e2541c-996073c4	KIT403341111794	\N	1	\N	\N	\N	2026-07-09 13:08:00.2708+00	2026-07-09 13:08:00.270807+00	\N
608	1	4PBA03294573	50808b18-00c2151c-189f0241	KIT403337868HZB	\N	1	\N	\N	\N	2026-07-09 13:08:00.274364+00	2026-07-09 13:08:00.274371+00	\N
609	1	4PBA03299370	00208c13-49e2541c-99e042b6	KIT403342279RWN	\N	1	\N	\N	\N	2026-07-09 13:08:00.277824+00	2026-07-09 13:08:00.277831+00	\N
610	1	4PBA03293065	50181806-4992211c-59b03279	KIT4033363806ZP	SL-DF-9534567-75625-72	1	\N	\N	\N	2026-07-09 13:08:00.281258+00	2026-07-09 13:08:00.281264+00	\N
611	1	4PBA03294603	50588d81-03220e1c-18c3d20c	KIT403337881S66	\N	1	\N	\N	\N	2026-07-09 13:08:00.284717+00	2026-07-09 13:08:00.284723+00	\N
612	1	4PBA03298101	20300406-c7e13c1c-991c75cb	KIT403341163ZN7	\N	1	\N	\N	\N	2026-07-09 13:08:00.288139+00	2026-07-09 13:08:00.288146+00	\N
613	1	4PBA03286755	20a00f81-c191891b-985ac549	KIT4033302354MC	\N	1	\N	\N	\N	2026-07-09 13:08:00.291576+00	2026-07-09 13:08:00.291582+00	\N
615	1	4PBA03298090	0090171a-03c01c1c-185fd16c	KIT403341128QN4	\N	1	\N	\N	\N	2026-07-09 13:08:00.298486+00	2026-07-09 13:08:00.298492+00	\N
616	1	4PBA03299311	00401605-45e22c1c-5938c19c	KIT403342249SRR	\N	1	\N	\N	\N	2026-07-09 13:08:00.302039+00	2026-07-09 13:08:00.302045+00	\N
617	1	4PBA03298075	2090031c-03c01c1c-185f601b	KIT4033411366HS	\N	1	\N	\N	\N	2026-07-09 13:08:00.305562+00	2026-07-09 13:08:00.305569+00	\N
618	1	4PBA03299293	20b0881c-48e2541c-d938707c	KIT4033422742TZ	\N	1	\N	\N	\N	2026-07-09 13:08:00.309104+00	2026-07-09 13:08:00.309111+00	\N
598	1	4PBA03293085	00908104-03c01c1c-18db0b9c	KIT403336376V5B	SL-DF-9448627-20871-66	3	\N	\N	\N	2026-07-09 13:08:00.026188+00	2026-07-09 13:08:00.026195+00	\N
619	1	4PBA03298111	30880388-c751551c-d9bca033	KIT403341164BBD	\N	1	\N	\N	\N	2026-07-09 13:08:00.312786+00	2026-07-09 13:08:00.312793+00	\N
620	1	4PBA03286811	10280885-49e2541c-99dcdb6a	KIT4033302664N8	\N	1	\N	\N	\N	2026-07-09 13:08:00.316545+00	2026-07-09 13:08:00.316553+00	\N
621	1	4PBA03286737	50388d1f-45e22c1c-59385367	KIT4033302424V5	\N	1	\N	\N	\N	2026-07-09 13:08:00.320247+00	2026-07-09 13:08:00.320254+00	\N
622	1	4PBA03328590JRX	50280c19-01f0541c-d9688502	KIT4033716758S5	\N	1	\N	\N	\N	2026-07-09 13:08:00.323909+00	2026-07-09 13:08:00.323916+00	\N
623	1	4PBA03299255	10889086-c751551c-d9b8eb6e	KIT403342229GNJ	\N	1	\N	\N	\N	2026-07-09 13:08:00.327499+00	2026-07-09 13:08:00.327506+00	\N
624	1	4PBA03299275	40b0851b-48e2541c-d9b41b03	KIT403342200X87	\N	1	\N	\N	\N	2026-07-09 13:08:00.331152+00	2026-07-09 13:08:00.33116+00	\N
625	1	4PBA03328689SD6	10180884-86c15c1c-d9e86326	KIT403371732WGV	\N	1	\N	\N	\N	2026-07-09 13:08:00.334755+00	2026-07-09 13:08:00.334762+00	\N
626	1	4PBA03290300	3028888e-45e22c1c-593c4077	KIT403334170M26	\N	1	\N	\N	\N	2026-07-09 13:08:00.338367+00	2026-07-09 13:08:00.338374+00	\N
627	1	4PBA03295675	3098059e-c191891b-98da0949	KIT403338899QMG	\N	1	\N	\N	\N	2026-07-09 13:08:00.342023+00	2026-07-09 13:08:00.342031+00	\N
628	1	4PBA03328657JW7	30789481-01c2151c-1847985b	KIT403371690VG6	\N	1	\N	\N	\N	2026-07-09 13:08:00.345658+00	2026-07-09 13:08:00.345665+00	\N
629	1	4PBA03328613PDH	00201685-82a13d1c-99b4598c	KIT403371722TC4	\N	1	\N	\N	\N	2026-07-09 13:08:00.3491+00	2026-07-09 13:08:00.349105+00	\N
630	1	4PBA03290262	50c8018e-03c01c1c-18d30192	KIT403334197F8G	\N	1	\N	\N	\N	2026-07-09 13:08:00.35266+00	2026-07-09 13:08:00.352668+00	\N
631	1	4PBA03290055	5048821f-c7e13c1c-9918a46a	KIT403334030P56	\N	1	\N	\N	\N	2026-07-09 13:08:00.356164+00	2026-07-09 13:08:00.35617+00	\N
632	1	4PBA03290296	00c80d04-45b2291c-187f93c6	KIT403334176HQ6	\N	1	\N	\N	\N	2026-07-09 13:08:00.359633+00	2026-07-09 13:08:00.359639+00	\N
633	1	4PBA03290219	1068838c-c751551c-d9407489	KIT403334159CNH	\N	1	\N	\N	\N	2026-07-09 13:08:00.363073+00	2026-07-09 13:08:00.363079+00	\N
634	1	4PBA03290227	5028818e-45e22c1c-593cf0e9	KIT403334153MDP	\N	1	\N	\N	\N	2026-07-09 13:08:00.366641+00	2026-07-09 13:08:00.366648+00	\N
635	1	4PBA03290253	30a0951a-45e22c1c-59249582	KIT403334178P45	\N	1	\N	\N	\N	2026-07-09 13:08:00.370396+00	2026-07-09 13:08:00.370404+00	\N
636	1	4PBA03299207	40b0091a-48e2541c-d9b880e2	KIT403342183HD8	\N	1	\N	\N	\N	2026-07-09 13:08:00.37399+00	2026-07-09 13:08:00.373998+00	\N
637	1	4PBA03331014C4F	20209505-82a13d1c-99b477b1	KIT403374401VZH	\N	1	\N	\N	\N	2026-07-09 13:08:00.377665+00	2026-07-09 13:08:00.377671+00	\N
638	1	4PBA03299216	00888c85-c751551c-d9b8fb12	KIT403342179FW5	\N	1	\N	\N	\N	2026-07-09 13:08:00.381265+00	2026-07-09 13:08:00.381273+00	\N
639	1	4PBA03290284	30581120-c751551c-d9c4511c	KIT4033341886MV	\N	1	\N	\N	\N	2026-07-09 13:08:00.38486+00	2026-07-09 13:08:00.384868+00	\N
640	1	4PBA03328620VWS	50200b89-82a13d1c-99342910	KIT4033717236XM	\N	1	\N	\N	\N	2026-07-09 13:08:00.388465+00	2026-07-09 13:08:00.388477+00	\N
641	1	4PBA03295706	20a09611-c751551c-d9b46786	KIT4033388859BP	\N	1	\N	\N	\N	2026-07-09 13:08:00.392033+00	2026-07-09 13:08:00.392041+00	\N
642	1	4PBA033309785H9	30189694-01f0541c-d96ca3da	KIT403374424J6N	\N	1	\N	\N	\N	2026-07-09 13:08:00.395498+00	2026-07-09 13:08:00.395506+00	\N
643	1	4PBA03299213	10209d12-c7e13c1c-991c2b15	KIT4033421812J5	\N	1	\N	\N	\N	2026-07-09 13:08:00.39907+00	2026-07-09 13:08:00.399078+00	\N
644	1	4PBA03328676NN6	10880883-84c0501c-d9a8ab4c	KIT403371744X7Q	\N	1	\N	\N	\N	2026-07-09 13:08:00.402736+00	2026-07-09 13:08:00.402745+00	\N
645	1	4PBA03328579KW4	50288b0b-07a1281c-59187b7e	KIT403371607GDZ	\N	1	\N	\N	\N	2026-07-09 13:08:00.406597+00	2026-07-09 13:08:00.406606+00	\N
646	1	4PBA03290075	20689f8c-c751551c-d9402300	KIT4033340816VW	\N	1	\N	\N	\N	2026-07-09 13:08:00.410489+00	2026-07-09 13:08:00.410499+00	\N
647	1	4PBA03328686MTT	10888582-84c0501c-d9a8bae5	KIT403371740NPR	\N	1	\N	\N	\N	2026-07-09 13:08:00.414479+00	2026-07-09 13:08:00.414489+00	\N
648	1	4PBA03299270	2080939a-07a1281c-599cd6be	KIT4033422196XB	\N	1	\N	\N	\N	2026-07-09 13:08:00.418525+00	2026-07-09 13:08:00.418535+00	\N
649	1	4PBA03295659	50b09a81-48e2541c-d9b47a74	KIT403338879QR5	\N	1	\N	\N	\N	2026-07-09 13:08:00.422564+00	2026-07-09 13:08:00.422574+00	\N
650	1	4PBA03299276	50200011-c7e13c1c-99a06048	KIT403342210G27	\N	1	\N	\N	\N	2026-07-09 13:08:00.42656+00	2026-07-09 13:08:00.42657+00	\N
652	1	4PBA03290234	30688901-c751551c-d9c0f39e	KIT403334182V6M	\N	1	\N	\N	\N	2026-07-09 13:08:00.434619+00	2026-07-09 13:08:00.434629+00	\N
653	1	4PBA03290229	40289b8e-45e22c1c-59380b0b	KIT403334147G9X	\N	1	\N	\N	\N	2026-07-09 13:08:00.43858+00	2026-07-09 13:08:00.43859+00	\N
654	1	4PBA03295697	1090091c-03c01c1c-18df3032	KIT403338889MN2	\N	1	\N	\N	\N	2026-07-09 13:08:00.442642+00	2026-07-09 13:08:00.442652+00	\N
655	1	4PBA03299271	1078088b-07a1281c-59205046	KIT403342220GFF	\N	1	\N	\N	\N	2026-07-09 13:08:00.446629+00	2026-07-09 13:08:00.446639+00	\N
656	1	4PBA03331399TR8	20700e06-45e22c1c-592c955e	KIT403374412R49	\N	1	\N	\N	\N	2026-07-09 13:08:00.450649+00	2026-07-09 13:08:00.450659+00	\N
657	1	4PBA03290078	10289195-45e22c1c-59b86ba1	KIT4033340349NX	\N	1	\N	\N	\N	2026-07-09 13:08:00.454617+00	2026-07-09 13:08:00.454627+00	\N
658	1	4PBA03299203	30400f06-45e22c1c-59383196	KIT403342192Z9G	\N	1	\N	\N	\N	2026-07-09 13:08:00.458621+00	2026-07-09 13:08:00.458631+00	\N
659	1	4PBA03290222	50b00b87-49e2541c-99d8451e	KIT403334149ZQX	\N	1	\N	\N	\N	2026-07-09 13:08:00.462632+00	2026-07-09 13:08:00.462642+00	\N
660	1	4PBA03299252	00b00d1c-48e2541c-d9b890e2	KIT403342212FDJ	\N	1	\N	\N	\N	2026-07-09 13:08:00.466661+00	2026-07-09 13:08:00.466671+00	\N
661	1	4PBA03299273	10b0141c-48e2541c-d9385159	KIT4033422022K5	\N	1	\N	\N	\N	2026-07-09 13:08:00.470642+00	2026-07-09 13:08:00.470652+00	\N
662	1	4PBA03290003	20288792-45e22c1c-59bcd0a8	KIT4033340406WF	\N	1	\N	\N	\N	2026-07-09 13:08:00.474631+00	2026-07-09 13:08:00.474641+00	\N
663	1	4PBA03299263	10681398-c751551c-d94025ad	KIT403342208KWS	\N	1	\N	\N	\N	2026-07-09 13:08:00.478636+00	2026-07-09 13:08:00.478647+00	\N
664	1	4PBA03299219	1090861c-03c01c1c-18dbfa19	KIT403342175JZR	\N	1	\N	\N	\N	2026-07-09 13:08:00.482645+00	2026-07-09 13:08:00.482655+00	\N
665	1	4PBA03299208	10b0151a-48e2541c-d938611b	KIT403342180WFP	\N	1	\N	\N	\N	2026-07-09 13:08:00.486649+00	2026-07-09 13:08:00.486659+00	\N
666	1	4PBA03295698	1090841c-03c01c1c-18dbcb69	KIT403338904C2T	\N	1	\N	\N	\N	2026-07-09 13:08:00.490653+00	2026-07-09 13:08:00.490662+00	\N
668	1	4PBA03328611DT4	50388ca2-02f0541c-d97454d2	KIT403371725PS4	\N	1	\N	\N	\N	2026-07-09 13:08:00.498694+00	2026-07-09 13:08:00.498704+00	\N
669	1	4PBA03328589DDB	40801f10-00c2151c-189f044f	KIT403371674XZG	\N	1	\N	\N	\N	2026-07-09 13:08:00.502739+00	2026-07-09 13:08:00.502749+00	\N
670	1	4PBA03290144	10289c8f-45e22c1c-59389bbd	KIT4033340636HG	\N	1	\N	\N	\N	2026-07-09 13:08:00.506784+00	2026-07-09 13:08:00.506794+00	\N
671	1	4PBA03290205	20500f91-4992211c-59240a22	KIT4033341624CB	\N	1	\N	\N	\N	2026-07-09 13:08:00.510809+00	2026-07-09 13:08:00.510819+00	\N
672	1	4PBA03290136	40b09188-49e2541c-9958a423	KIT403334060JG9	SL-DF-9357705-83575-72	1	\N	\N	\N	2026-07-09 13:08:00.514817+00	2026-07-09 13:08:00.514827+00	\N
673	1	4PBA03299267	10200613-49e2541c-99e0336e	KIT403342205WWP	\N	1	\N	\N	\N	2026-07-09 13:08:00.518793+00	2026-07-09 13:08:00.518803+00	\N
674	1	4PBA03290134	40b08f87-49e2541c-99d8449e	KIT403334056HTZ	\N	1	\N	\N	\N	2026-07-09 13:08:00.522758+00	2026-07-09 13:08:00.522767+00	\N
675	1	4PBA03331409MPS	00601613-00c2151c-1827506f	KIT4033744052NS	\N	1	\N	\N	\N	2026-07-09 13:08:00.526747+00	2026-07-09 13:08:00.526757+00	\N
676	1	4PBA03328528X7K	00788e02-01c2151c-184758ed	KIT403371683V58	\N	1	\N	\N	\N	2026-07-09 13:08:00.530738+00	2026-07-09 13:08:00.530747+00	\N
677	1	4PBA03299257	1088070b-c751551c-d93c3184	KIT40334222352D	\N	1	\N	\N	\N	2026-07-09 13:08:00.534735+00	2026-07-09 13:08:00.534744+00	\N
678	1	4PBA03328548PST	40400822-02f0541c-d9f4a121	KIT403371630D8Z	\N	1	\N	\N	\N	2026-07-09 13:08:00.538747+00	2026-07-09 13:08:00.538757+00	\N
679	1	4PBA03299262	4068929c-c751551c-d940735c	KIT403342216K4Q	\N	1	\N	\N	\N	2026-07-09 13:08:00.542788+00	2026-07-09 13:08:00.542798+00	\N
680	1	4PBA03290141	50c01716-c751551c-d93065a6	KIT403334069SN2	\N	1	\N	\N	\N	2026-07-09 13:08:00.546819+00	2026-07-09 13:08:00.546829+00	\N
681	1	4PBA03290245	30588922-c751551c-d9c06b4f	KIT4033341877KQ	\N	1	\N	\N	\N	2026-07-09 13:08:00.550811+00	2026-07-09 13:08:00.550821+00	\N
682	1	4PBA03290082	3098059e-c7e13c1c-999cf83a	KIT403334033DRV	\N	1	\N	\N	\N	2026-07-09 13:08:00.554758+00	2026-07-09 13:08:00.554768+00	\N
683	1	4PBA03328614XFN	00a08d9c-46c0081c-d8b206a4	KIT403371724G8T	\N	1	\N	\N	\N	2026-07-09 13:08:00.558774+00	2026-07-09 13:08:00.558784+00	\N
686	1	4PBA03290143	50289990-45e22c1c-59383b99	KIT40333406128N	\N	1	\N	\N	\N	2026-07-09 13:08:00.571593+00	2026-07-09 13:08:00.571604+00	\N
687	1	4PBA03290185	00b09986-49e2541c-99d813c7	KIT403334160TJV	\N	1	\N	\N	\N	2026-07-09 13:08:00.5756+00	2026-07-09 13:08:00.57561+00	\N
688	1	4PBA03299264	40989e0e-c191891b-985a97a3	KIT4033422244Z4	\N	1	\N	\N	\N	2026-07-09 13:08:00.579656+00	2026-07-09 13:08:00.579667+00	\N
689	1	4PBA03290091	3080968d-45b2291c-598c2118	KIT403334035NCM	\N	1	\N	\N	\N	2026-07-09 13:08:00.583701+00	2026-07-09 13:08:00.583711+00	\N
692	1	4PBA03331383486	30280410-05220e1c-18a7c20c	KIT403374409VGT	\N	1	\N	\N	\N	2026-07-09 13:08:00.595777+00	2026-07-09 13:08:00.595788+00	\N
694	1	4PBA03299211	0078169a-c751551c-d93cc912	KIT403342184CNX	\N	1	\N	\N	\N	2026-07-09 13:08:00.603893+00	2026-07-09 13:08:00.603903+00	\N
695	1	4PBA03290107	4058121f-c751551c-d9c4807b	KIT4033340515RQ	\N	1	\N	\N	\N	2026-07-09 13:08:00.607952+00	2026-07-09 13:08:00.607963+00	\N
696	1	4PBA03328674BG4	40881f82-84c0501c-d9acd01c	KIT403371742ZGW	\N	1	\N	\N	\N	2026-07-09 13:08:00.612017+00	2026-07-09 13:08:00.612028+00	\N
697	1	4PBA03299285	10402008-45e22c1c-59b8f132	KIT403342198MFN	\N	1	\N	\N	\N	2026-07-09 13:08:00.615974+00	2026-07-09 13:08:00.615984+00	\N
698	1	4PBA03299089	40208513-49e2541c-9960236e	KIT4033420985JQ	\N	1	\N	\N	\N	2026-07-09 13:08:00.619987+00	2026-07-09 13:08:00.619998+00	\N
699	1	4PBA03290266	5028978e-45e22c1c-59380b0b	KIT403334193VDD	\N	1	\N	\N	\N	2026-07-09 13:08:00.624089+00	2026-07-09 13:08:00.624099+00	\N
701	1	4PBA03328621HD9	50400022-02f0541c-d974310c	KIT403371714W5N	\N	1	\N	\N	\N	2026-07-09 13:08:00.632144+00	2026-07-09 13:08:00.632154+00	\N
702	1	4PBA03290018	20701d0c-45b2291c-5910a06d	KIT403334029N88	\N	1	\N	\N	\N	2026-07-09 13:08:00.883819+00	2026-07-09 13:08:00.883834+00	\N
703	1	4PBA03299284	20789699-c751551c-d93cb76e	KIT403342199VW2	\N	1	\N	\N	\N	2026-07-09 13:08:00.896055+00	2026-07-09 13:08:00.896066+00	\N
704	1	4PBA03290259	40c01517-c751551c-d9b0e5a8	KIT403334194T5J	\N	1	\N	\N	\N	2026-07-09 13:08:00.90006+00	2026-07-09 13:08:00.90007+00	\N
705	1	4PBA0332868556K	50781705-01c2151c-1847ca7a	KIT403371733P2G	\N	1	\N	\N	\N	2026-07-09 13:08:00.903955+00	2026-07-09 13:08:00.903965+00	\N
706	1	4PBA03299210	00780d99-c751551c-d93cd968	KIT4033421857H7	\N	1	\N	\N	\N	2026-07-09 13:08:00.907849+00	2026-07-09 13:08:00.907859+00	\N
707	1	4PBA03299245	2068959b-c751551c-d9407332	KIT4033422269WW	\N	1	\N	\N	\N	2026-07-09 13:08:00.932546+00	2026-07-09 13:08:00.932556+00	\N
708	1	4PBA03290149	50488b23-c7e13c1c-991854dc	KIT403334047D4G	\N	1	\N	\N	\N	2026-07-09 13:08:00.936539+00	2026-07-09 13:08:00.936549+00	\N
709	1	4PBA03328617DMC	10888382-84c0501c-d9288b60	KIT403371718DPR	\N	1	\N	\N	\N	2026-07-09 13:08:00.94055+00	2026-07-09 13:08:00.94056+00	\N
710	1	4PBA03290063	30b08988-49e2541c-9958b5d8	KIT403334038S9H	\N	1	\N	\N	\N	2026-07-09 13:08:00.944544+00	2026-07-09 13:08:00.944553+00	\N
712	1	4PBA03328795JTB	10889183-84c0501c-d928aa14	KIT403371935VJ5	\N	1	\N	\N	\N	2026-07-09 13:08:00.952451+00	2026-07-09 13:08:00.952461+00	\N
714	1	4PBA03290073	30b00281-82a13d1c-992ca43e	KIT40333405926H	\N	1	\N	\N	\N	2026-07-09 13:08:00.960341+00	2026-07-09 13:08:00.960351+00	\N
716	1	4PBA03290140	30c01a17-c751551c-d9b03505	KIT403334072Q5G	\N	1	\N	\N	\N	2026-07-09 13:08:00.968241+00	2026-07-09 13:08:00.96825+00	\N
717	1	4PBA03290172	20b00f88-49e2541c-9958a69f	KIT4033341508MD	\N	1	\N	\N	\N	2026-07-09 13:08:00.972168+00	2026-07-09 13:08:00.972178+00	\N
718	1	4PBA03329894WWG	10209c0f-82a13d1c-993487e2	KIT403374399VV4	\N	1	\N	\N	\N	2026-07-09 13:08:00.976108+00	2026-07-09 13:08:00.976118+00	\N
719	1	4PBA03290054	30408a8f-c7e13c1c-99982834	KIT403334042RK4	\N	1	\N	\N	\N	2026-07-09 13:08:00.980035+00	2026-07-09 13:08:00.980045+00	\N
720	1	4PBA03294635	30309f85-c7e13c1c-999c63e1	KIT4033379015P8	\N	1	\N	\N	\N	2026-07-09 13:08:00.984015+00	2026-07-09 13:08:00.984025+00	\N
721	1	4PBA03290120	50408290-c7e13c1c-999818b8	KIT403334078S72	\N	1	\N	\N	\N	2026-07-09 13:08:00.988033+00	2026-07-09 13:08:00.988043+00	\N
722	1	4PBA03299209	20b0891c-48e2541c-d9b41b6b	KIT4033421828HH	\N	1	\N	\N	\N	2026-07-09 13:08:00.992038+00	2026-07-09 13:08:00.992048+00	\N
723	1	4PBA03290243	30c89490-03c01c1c-18d37007	KIT403334186B24	\N	1	\N	\N	\N	2026-07-09 13:08:00.996099+00	2026-07-09 13:08:00.99611+00	\N
724	1	4PBA03328588HXQ	1080060e-00c2151c-189f83cc	KIT40337167244S	\N	1	\N	\N	\N	2026-07-09 13:08:01.000134+00	2026-07-09 13:08:01.000145+00	\N
725	1	4PBA03299256	50888e85-c751551c-d9b8ab70	KIT403342195Z86	\N	1	\N	\N	\N	2026-07-09 13:08:01.004184+00	2026-07-09 13:08:01.004195+00	\N
726	1	4PBA03299215	50208109-c7e13c1c-9920b086	KIT403342177VJT	\N	1	\N	\N	\N	2026-07-09 13:08:01.008318+00	2026-07-09 13:08:01.008328+00	\N
727	1	4PBA03328692FGK	00280b16-01f0541c-d9682575	KIT403371738G57	\N	1	\N	\N	\N	2026-07-09 13:08:01.012434+00	2026-07-09 13:08:01.012444+00	\N
728	1	4PBA03290110	40b00787-49e2541c-99d8451e	KIT403334053G6V	\N	1	\N	\N	\N	2026-07-09 13:08:01.016507+00	2026-07-09 13:08:01.016517+00	\N
729	1	4PBA03295705	50308b0b-c7e13c1c-991ce45d	KIT403338874H4W	SL-DF-9679012-63921-63	1	\N	\N	\N	2026-07-09 13:08:01.020588+00	2026-07-09 13:08:01.020598+00	\N
730	1	4PBA03290084	40b08589-48e2541c-d9b48b8e	KIT403334058M2K	\N	1	\N	\N	\N	2026-07-09 13:08:01.024606+00	2026-07-09 13:08:01.024616+00	\N
732	1	4PBA03328694JNS	50280a17-01f0541c-d9e88407	KIT403371737924	\N	1	\N	\N	\N	2026-07-09 13:08:01.032649+00	2026-07-09 13:08:01.032659+00	\N
733	1	4PBA03299260	20400e06-45e22c1c-5938b1e8	KIT4033421974FM	\N	1	\N	\N	\N	2026-07-09 13:08:01.036656+00	2026-07-09 13:08:01.036666+00	\N
734	1	4PBA0332861879W	00200a85-82a13d1c-99b4b812	KIT403371720VDP	\N	1	\N	\N	\N	2026-07-09 13:08:01.040699+00	2026-07-09 13:08:01.04071+00	\N
735	1	4PBA03290213	50c08e16-c751551c-d93033d2	KIT4033341582B8	\N	1	\N	\N	\N	2026-07-09 13:08:01.044775+00	2026-07-09 13:08:01.044786+00	\N
736	1	4PBA03290066	20289394-45e22c1c-593c00bc	KIT403334036HKB	\N	1	\N	\N	\N	2026-07-09 13:08:01.04878+00	2026-07-09 13:08:01.04879+00	\N
737	1	4PBA03290207	40c89016-45b2291c-18ffa1da	KIT403334086RGM	\N	1	\N	\N	\N	2026-07-09 13:08:01.052793+00	2026-07-09 13:08:01.052803+00	\N
738	1	4PBA03299254	10b88314-01e16d1b-5846eabd	KIT403342227778	\N	1	\N	\N	\N	2026-07-09 13:08:01.0568+00	2026-07-09 13:08:01.05681+00	\N
739	1	4PBA03290272	40689b00-c751551c-d9400324	KIT403334185ZXX	\N	1	\N	\N	\N	2026-07-09 13:08:01.062189+00	2026-07-09 13:08:01.062199+00	\N
740	1	4PBA03328587GMR	20808814-00c2151c-181fd3c5	KIT403371678WD9	\N	1	\N	\N	\N	2026-07-09 13:08:01.066191+00	2026-07-09 13:08:01.066201+00	\N
741	1	4PBA03299253	50b00d19-48e2541c-d9b88062	KIT403342221G4F	\N	1	\N	\N	\N	2026-07-09 13:08:01.07016+00	2026-07-09 13:08:01.07017+00	\N
742	1	4PBA03328546C8X	10589b0e-02f0541c-d9ecbbe5	KIT403371717GTS	\N	1	\N	\N	\N	2026-07-09 13:08:01.074156+00	2026-07-09 13:08:01.074166+00	\N
743	1	4PBA03290114	2068898b-c751551c-d9c0d3b2	KIT403334050D5R	\N	1	\N	\N	\N	2026-07-09 13:08:01.078116+00	2026-07-09 13:08:01.078125+00	\N
744	1	4PBA03295729	2018059b-49e2541c-99e4398c	KIT403338880X6R	\N	1	\N	\N	\N	2026-07-09 13:08:01.082138+00	2026-07-09 13:08:01.082148+00	\N
745	1	4PBA03299249	1090831c-03c01c1c-185fc064	KIT403342222KPN	\N	1	\N	\N	\N	2026-07-09 13:08:01.086161+00	2026-07-09 13:08:01.086171+00	\N
746	1	4PBA03329884CRM	20200e0d-82a13d1c-99b40984	KIT403374423FSP	\N	1	\N	\N	\N	2026-07-09 13:08:01.090212+00	2026-07-09 13:08:01.090222+00	\N
747	1	4PBA03331407Z8C	40280608-01f0541c-d9e8446b	KIT403374402C5W	\N	1	\N	\N	\N	2026-07-09 13:08:01.094244+00	2026-07-09 13:08:01.094254+00	\N
748	1	4PBA033286072FV	40201287-82a13d1c-99b469a8	KIT403371728CC9	\N	1	\N	\N	\N	2026-07-09 13:08:01.098338+00	2026-07-09 13:08:01.098347+00	\N
749	1	4PBA03328671Z6B	40281516-01f0541c-d968f6dc	KIT403371745WKK	\N	1	\N	\N	\N	2026-07-09 13:08:01.102354+00	2026-07-09 13:08:01.102363+00	\N
750	1	4PBA033313876T4	50a00087-04220e1c-d8de2a5d	KIT403374420DZ2	\N	1	\N	\N	\N	2026-07-09 13:08:01.106537+00	2026-07-09 13:08:01.106547+00	\N
751	1	4PBA03290275	00a0191a-45e22c1c-59a417af	KIT40333419242K	\N	1	\N	\N	\N	2026-07-09 13:08:01.11055+00	2026-07-09 13:08:01.11056+00	\N
752	1	4PBA03295688	50289703-45e22c1c-5938bb1e	KIT4033388826S6	\N	1	\N	\N	\N	2026-07-09 13:08:01.114553+00	2026-07-09 13:08:01.114563+00	\N
753	1	4PBA03290145	10288395-45e22c1c-59bcc01c	KIT403334057JQZ	\N	1	\N	\N	\N	2026-07-09 13:08:01.118475+00	2026-07-09 13:08:01.118484+00	\N
754	1	4PBA033286305NC	10208406-01f0541c-d9e8482b	KIT403371712B25	\N	1	\N	\N	\N	2026-07-09 13:08:01.12249+00	2026-07-09 13:08:01.1225+00	\N
755	1	4PBA03328681VD2	40208409-45e22c1c-59bc442d	KIT403371741JG5	\N	1	\N	\N	\N	2026-07-09 13:08:01.12653+00	2026-07-09 13:08:01.12654+00	\N
756	1	4PBA03290188	00289a8f-45e22c1c-59b89a2f	KIT4033341572TP	\N	1	\N	\N	\N	2026-07-09 13:08:01.130509+00	2026-07-09 13:08:01.130519+00	\N
757	1	4PBA03295710	40889c0a-c751551c-d938eb0e	KIT40333887755D	\N	1	\N	\N	\N	2026-07-09 13:08:01.134503+00	2026-07-09 13:08:01.134513+00	\N
758	1	4PBA03290070	50c09a16-c751551c-d9b0a216	KIT403334076FBF	\N	1	\N	\N	\N	2026-07-09 13:08:01.138514+00	2026-07-09 13:08:01.138524+00	\N
759	1	4PBA03328691RMB	40188486-86c15c1c-d968c374	KIT403371743ZVN	\N	1	\N	\N	\N	2026-07-09 13:08:01.142561+00	2026-07-09 13:08:01.142571+00	\N
760	1	4PBA03290244	00c8198f-03c01c1c-18d31330	KIT403334145QBF	\N	1	\N	\N	\N	2026-07-09 13:08:01.146581+00	2026-07-09 13:08:01.146591+00	\N
762	1	4PBA03290113	2068948b-c751551c-d94013e7	KIT403334082FMC	\N	1	\N	\N	\N	2026-07-09 13:08:01.154555+00	2026-07-09 13:08:01.154565+00	\N
763	1	4PBA03290108	2058111b-c751551c-d9c44184	KIT403334066ZH9	\N	1	\N	\N	\N	2026-07-09 13:08:01.158672+00	2026-07-09 13:08:01.158682+00	\N
764	1	4PBA03290137	50289a91-45e22c1c-59b88a2b	KIT40333407124B	\N	1	\N	\N	\N	2026-07-09 13:08:01.162667+00	2026-07-09 13:08:01.162677+00	\N
765	1	4PBA03299206	10089b8a-01c2151c-185b7631	KIT403342186ZVG	\N	1	\N	\N	\N	2026-07-09 13:08:01.166697+00	2026-07-09 13:08:01.166707+00	\N
766	1	4PBA0333139752J	20181d91-01f0541c-d96c53d1	KIT403374413SKN	\N	1	\N	\N	\N	2026-07-09 13:08:01.170724+00	2026-07-09 13:08:01.170734+00	\N
767	1	4PBA03328612G9W	00201787-82a13d1c-99b47931	KIT403371727MRZ	\N	1	\N	\N	\N	2026-07-09 13:08:01.174705+00	2026-07-09 13:08:01.174715+00	\N
768	1	4PBA033309862B8	00208e18-45e22c1c-59bcd36d	KIT4033744267VP	\N	1	\N	\N	\N	2026-07-09 13:08:01.178687+00	2026-07-09 13:08:01.178701+00	\N
769	1	4PBA03290264	50a01811-45e22c1c-59a44731	KIT40333418067J	\N	1	\N	\N	\N	2026-07-09 13:08:01.182765+00	2026-07-09 13:08:01.182774+00	\N
770	1	4PBA03290162	00289794-45e22c1c-59381b33	KIT403334044K27	\N	1	\N	\N	\N	2026-07-09 13:08:01.186759+00	2026-07-09 13:08:01.186769+00	\N
771	1	4PBA03294580	10509296-c751551c-d9c4a283	KIT403337903R9H	\N	1	\N	\N	\N	2026-07-09 13:08:01.190707+00	2026-07-09 13:08:01.190717+00	\N
772	1	4PBA03299214	10988413-c191891b-98da1813	KIT403342178D7V	\N	1	\N	\N	\N	2026-07-09 13:08:01.194902+00	2026-07-09 13:08:01.194916+00	\N
773	1	4PBA03328582R8Z	10508f04-02f0541c-d97064e7	KIT403371682QJP	\N	1	\N	\N	\N	2026-07-09 13:08:01.199647+00	2026-07-09 13:08:01.19966+00	\N
775	1	4PBA03287230	10b89c88-c751551c-d9304776	KIT4033421892WQ	\N	1	\N	\N	\N	2026-07-09 13:08:01.220782+00	2026-07-09 13:08:01.220795+00	\N
776	1	4PBA03295692	2018049b-49e2541c-9964b90e	KIT403338903GZG	\N	1	\N	\N	\N	2026-07-09 13:08:01.230378+00	2026-07-09 13:08:01.230391+00	\N
777	1	4PBA03328537XRP	10189c8f-86c15c1c-d9e881e2	KIT4033716812ZW	\N	1	\N	\N	\N	2026-07-09 13:08:01.24644+00	2026-07-09 13:08:01.246454+00	\N
778	1	4PBA03328578XPS	50288118-01f0541c-d9684473	KIT403371677WM2	\N	1	\N	\N	\N	2026-07-09 13:08:01.262412+00	2026-07-09 13:08:01.262427+00	\N
779	1	4PBA03290294	10289193-45e22c1c-59b85bc9	KIT403334173F44	\N	1	\N	\N	\N	2026-07-09 13:08:01.270324+00	2026-07-09 13:08:01.270336+00	\N
780	1	4PBA03299218	30400e1f-46c0081c-d8b22020	KIT403342176FH6	\N	1	\N	\N	\N	2026-07-09 13:08:01.283645+00	2026-07-09 13:08:01.28366+00	\N
781	1	4PBA03295682	50888109-c751551c-d93cc04e	KIT40333890588Z	\N	1	\N	\N	\N	2026-07-09 13:08:01.298349+00	2026-07-09 13:08:01.298363+00	\N
782	1	4PBA03290265	00a09912-45e22c1c-59a444be	KIT403334184MRQ	\N	1	\N	\N	\N	2026-07-09 13:08:01.318368+00	2026-07-09 13:08:01.318382+00	\N
783	1	4PBA03290291	30689400-c751551c-d9403397	KIT403334174HSZ	\N	1	\N	\N	\N	2026-07-09 13:08:01.323355+00	2026-07-09 13:08:01.323366+00	\N
784	1	4PBA03290076	00688b8b-c751551c-d9c0c31c	KIT403334037JDJ	\N	1	\N	\N	\N	2026-07-09 13:08:01.335358+00	2026-07-09 13:08:01.335373+00	\N
786	1	4PBA03290215	20c0041c-c751551c-d9b0e44e	KIT403334161H87	\N	1	\N	\N	\N	2026-07-09 13:08:01.37126+00	2026-07-09 13:08:01.371275+00	\N
787	1	4PBA03294655	50900d00-0720721b-988e33ab	KIT403337895SM8	\N	1	\N	\N	\N	2026-07-09 13:08:01.38222+00	2026-07-09 13:08:01.382231+00	\N
788	1	4PBA03299250	2090959b-03c01c1c-185baab5	KIT40334221385P	\N	1	\N	\N	\N	2026-07-09 13:08:01.390266+00	2026-07-09 13:08:01.390277+00	\N
790	1	4PBA0333139845C	00181692-01f0541c-d96c727e	KIT403374411RP4	\N	1	\N	\N	\N	2026-07-09 13:08:01.418252+00	2026-07-09 13:08:01.418262+00	\N
791	1	4PBA03299197	1078069a-c751551c-d9bce828	KIT403342193PB5	\N	1	\N	\N	\N	2026-07-09 13:08:01.434254+00	2026-07-09 13:08:01.434265+00	\N
792	1	4PBA03290154	50689702-c751551c-d9c0b24f	KIT403334055WBH	\N	1	\N	\N	\N	2026-07-09 13:08:01.450263+00	2026-07-09 13:08:01.450272+00	\N
793	1	4PBA0332845942Z	50700d12-01c2151c-184b8245	KIT403371601N8F	\N	1	\N	\N	\N	2026-07-09 13:08:01.470248+00	2026-07-09 13:08:01.470257+00	\N
794	1	4PBA03330985PRR	30209319-45e22c1c-593cc4dc	KIT403374427ZW5	\N	1	\N	\N	\N	2026-07-09 13:08:01.486051+00	2026-07-09 13:08:01.486063+00	\N
795	1	4PBA03299212	30781199-c751551c-d9bc89b1	KIT403342204PTZ	\N	1	\N	\N	\N	2026-07-09 13:08:01.489923+00	2026-07-09 13:08:01.489932+00	\N
796	1	4PBA03294612	40909295-03c01c1c-18db697f	KIT403337891N7D	\N	1	\N	\N	\N	2026-07-09 13:08:01.496476+00	2026-07-09 13:08:01.496485+00	\N
797	1	4PBA03290148	00588e20-c751551c-d9407b95	KIT403334052PZS	\N	1	\N	\N	\N	2026-07-09 13:08:01.516993+00	2026-07-09 13:08:01.517004+00	\N
798	1	4PBA03290287	50580a1f-c751551c-d94430cb	KIT4033341772KT	\N	1	\N	\N	\N	2026-07-09 13:08:01.537518+00	2026-07-09 13:08:01.537528+00	\N
799	1	4PBA03299279	00a08c0c-c191891b-985a93d3	KIT403342196W5T	\N	1	\N	\N	\N	2026-07-09 13:08:01.55805+00	2026-07-09 13:08:01.558062+00	\N
800	1	4PBA03290151	30488921-c7e13c1c-99984454	KIT403334049SBB	\N	1	\N	\N	\N	2026-07-09 13:08:01.574273+00	2026-07-09 13:08:01.574285+00	\N
801	1	4PBA03295715	50288c06-45e22c1c-59b85b5e	KIT403338875ZTW	\N	1	\N	\N	\N	2026-07-09 13:08:01.590259+00	2026-07-09 13:08:01.590271+00	\N
802	1	4PBA03328673QTD	40281218-01f0541c-d9e88540	KIT40337174655Z	\N	1	\N	\N	\N	2026-07-09 13:08:01.8664+00	2026-07-09 13:08:01.866414+00	\N
803	1	4PBA03299278	20208a0c-c7e13c1c-992090e9	KIT4033422079QQ	\N	1	\N	\N	\N	2026-07-09 13:08:01.888838+00	2026-07-09 13:08:01.888851+00	\N
804	1	4PBA03290152	50689901-c751551c-d9c0f241	KIT403334054BBW	\N	1	\N	\N	\N	2026-07-09 13:08:01.899464+00	2026-07-09 13:08:01.899476+00	\N
805	1	4PBA03290204	2068948c-c751551c-d9401353	KIT40333415458C	\N	1	\N	\N	\N	2026-07-09 13:08:01.922323+00	2026-07-09 13:08:01.922337+00	\N
806	1	4PBA03290153	20689402-c751551c-d940438f	KIT4033340456DM	\N	1	\N	\N	\N	2026-07-09 13:08:01.934286+00	2026-07-09 13:08:01.934296+00	\N
807	1	4PBA03331386W4T	10a0158f-04220e1c-d8620005	KIT403374421W9F	\N	1	\N	\N	\N	2026-07-09 13:08:01.950276+00	2026-07-09 13:08:01.950287+00	\N
808	1	4PBA03290180	30181c8b-84c0501c-d9ac92b7	KIT40333408997H	\N	1	\N	\N	\N	2026-07-09 13:08:01.970288+00	2026-07-09 13:08:01.970301+00	\N
809	1	4PBA03290282	4028858f-45e22c1c-593cf071	KIT4033341694NX	\N	1	\N	\N	\N	2026-07-09 13:08:01.982274+00	2026-07-09 13:08:01.982286+00	\N
810	1	4PBA03290179	2018048a-84c0501c-d9ac31b6	KIT403334156VDH	\N	1	\N	\N	\N	2026-07-09 13:08:01.994266+00	2026-07-09 13:08:01.994276+00	\N
811	1	4PBA03295701	00689784-c751551c-d9400324	KIT403338902PBJ	\N	1	\N	\N	\N	2026-07-09 13:08:02.014297+00	2026-07-09 13:08:02.01431+00	\N
785	1	4PBA03295699	1090851c-03c01c1c-18db7b1c	KIT403338881TMR	SL-DF-9118468-33634-64	3	\N	\N	\N	2026-07-09 13:08:01.354331+00	2026-07-09 13:08:01.354345+00	\N
813	1	4PBA03290225	50980b20-c191891b-985a5933	KIT403334163BBR	\N	1	\N	\N	\N	2026-07-09 13:08:02.050288+00	2026-07-09 13:08:02.050301+00	\N
814	1	4PBA03295533	20989389-c191891b-985ae8ce	KIT403338887M4K	\N	1	\N	\N	\N	2026-07-09 13:08:02.06696+00	2026-07-09 13:08:02.066971+00	\N
815	1	4PBA03295649	20288904-45e22c1c-593c503a	KIT403338897ZZG	\N	1	\N	\N	\N	2026-07-09 13:08:02.078273+00	2026-07-09 13:08:02.078284+00	\N
816	1	4PBA03299236	40b0921c-48e2541c-d934eb80	KIT40334221788J	\N	1	\N	\N	\N	2026-07-09 13:08:02.09428+00	2026-07-09 13:08:02.094292+00	\N
817	1	4PBA03295707	40a09c12-c751551c-d9b48780	KIT403338895NSH	\N	1	\N	\N	\N	2026-07-09 13:08:02.10226+00	2026-07-09 13:08:02.10227+00	\N
818	1	4PBA03328449QTN	10789e01-01c2151c-18c747d1	KIT403371550NCN	\N	1	\N	\N	\N	2026-07-09 13:08:02.118276+00	2026-07-09 13:08:02.118288+00	\N
819	1	4PBA033286159XC	20881a83-84c0501c-d9ac00e0	KIT403371721Z6Z	\N	1	\N	\N	\N	2026-07-09 13:08:02.12698+00	2026-07-09 13:08:02.126991+00	\N
821	1	4PBA03299266	4020200e-c7e13c1c-992022da	KIT403342201SMP	\N	1	\N	\N	\N	2026-07-09 13:08:02.162293+00	2026-07-09 13:08:02.162306+00	\N
822	1	4PBA03290159	50b00188-49e2541c-995835c7	KIT40333404695T	\N	1	\N	\N	\N	2026-07-09 13:08:02.194364+00	2026-07-09 13:08:02.194377+00	\N
823	1	4PBA03328704BKK	50788c01-01c2151c-1847a833	KIT403371731V57	\N	1	\N	\N	\N	2026-07-09 13:08:02.214318+00	2026-07-09 13:08:02.214332+00	\N
824	1	4PBA03271685	20488a1c-c7e13c1c-9918a4ee	KIT403342188R68	\N	1	\N	\N	\N	2026-07-09 13:08:02.230313+00	2026-07-09 13:08:02.230325+00	\N
825	1	4PBA03290277	50a01612-45e22c1c-5924b756	KIT4033341909M8	\N	1	\N	\N	\N	2026-07-09 13:08:02.250322+00	2026-07-09 13:08:02.250334+00	\N
826	1	4PBA03290201	30b80f8b-c751551c-d9b0b968	KIT4033341666SZ	\N	1	\N	\N	\N	2026-07-09 13:08:02.274334+00	2026-07-09 13:08:02.274344+00	\N
828	1	4PBA03290164	30b08a89-48e2541c-d9b44b7d	KIT4033340484Z5	\N	1	\N	\N	\N	2026-07-09 13:08:02.314312+00	2026-07-09 13:08:02.314324+00	\N
829	1	4PBA03290270	1058921f-c751551c-d9407b35	KIT403334196FC6	\N	1	\N	\N	\N	2026-07-09 13:08:02.334307+00	2026-07-09 13:08:02.334318+00	\N
830	1	4PBA03290208	00a89707-49e2541c-99d898b4	KIT403334165C9N	\N	1	\N	\N	\N	2026-07-09 13:08:02.35431+00	2026-07-09 13:08:02.354324+00	\N
831	1	4PBA03328596VFK	3038109a-46c0081c-d83295a8	KIT403371713M2D	\N	1	\N	\N	\N	2026-07-09 13:08:02.370297+00	2026-07-09 13:08:02.370309+00	\N
832	1	4PBA03287282	30209309-05220e1c-18a7d5ae	KIT4033421906BX	\N	1	\N	\N	\N	2026-07-09 13:08:02.386303+00	2026-07-09 13:08:02.386314+00	\N
833	1	4PBA03330977N8B	40208601-01f0541c-d9e87830	KIT403374422Z2G	\N	1	\N	\N	\N	2026-07-09 13:08:02.40233+00	2026-07-09 13:08:02.402344+00	\N
835	1	4PBA03290083	00b08c86-48e2541c-d934cb7e	KIT403334074C2M	\N	1	\N	\N	\N	2026-07-09 13:08:02.442323+00	2026-07-09 13:08:02.442336+00	\N
836	1	4PBA03328644THK	10708685-45e22c1c-59ac236e	KIT403371736TN6	\N	1	\N	\N	\N	2026-07-09 13:08:02.454302+00	2026-07-09 13:08:02.454315+00	\N
837	1	4PBA03290042	10b09289-48e2541c-d9346b38	KIT403334031TVH	\N	1	\N	\N	\N	2026-07-09 13:08:02.471056+00	2026-07-09 13:08:02.47107+00	\N
839	1	4PBA03328625K9K	40201e89-82a13d1c-99342ad9	KIT403371715FRT	\N	1	\N	\N	\N	2026-07-09 13:08:02.510352+00	2026-07-09 13:08:02.510363+00	\N
840	1	4PBA03290278	40c01416-c751551c-d930e57a	KIT403334183KNR	\N	1	\N	\N	\N	2026-07-09 13:08:02.522316+00	2026-07-09 13:08:02.522328+00	\N
841	1	4PBA03299280	10a0850c-c191891b-98da731b	KIT403342203HDS	\N	1	\N	\N	\N	2026-07-09 13:08:02.54465+00	2026-07-09 13:08:02.544666+00	\N
842	1	4PBA03290241	20c00516-c751551c-d930357c	KIT4033341445WR	\N	1	\N	\N	\N	2026-07-09 13:08:02.574463+00	2026-07-09 13:08:02.574477+00	\N
843	1	4PBA03290115	2068048d-c751551c-d9c07471	KIT40333407978N	\N	1	\N	\N	\N	2026-07-09 13:08:02.594361+00	2026-07-09 13:08:02.594375+00	\N
844	1	4PBA03299268	50208b12-49e2541c-99e0e25a	KIT40334221499M	\N	1	\N	\N	\N	2026-07-09 13:08:02.614385+00	2026-07-09 13:08:02.614396+00	\N
845	1	4PBA033285257FW	30280317-01f0541c-d96805dd	KIT403371673F4F	\N	1	\N	\N	\N	2026-07-09 13:08:02.630335+00	2026-07-09 13:08:02.630348+00	\N
846	1	4PBA03290256	40688601-c751551c-d9c0c319	KIT403334189FVH	\N	1	\N	\N	\N	2026-07-09 13:08:02.640838+00	2026-07-09 13:08:02.64085+00	\N
847	1	4PBA03290135	30b09f86-49e2541c-99584491	KIT4033340649C6	\N	1	\N	\N	\N	2026-07-09 13:08:02.661449+00	2026-07-09 13:08:02.661462+00	\N
848	1	4PBA03295733	40880708-c751551c-d93c2130	KIT403338871M26	\N	1	\N	\N	\N	2026-07-09 13:08:02.678325+00	2026-07-09 13:08:02.678338+00	\N
849	1	4PBA03299272	3078108b-07a1281c-59207124	KIT403342215KTX	\N	1	\N	\N	\N	2026-07-09 13:08:02.698337+00	2026-07-09 13:08:02.698349+00	\N
850	1	4PBA03290094	40b08687-49e2541c-99d834bf	KIT40333407728F	\N	1	\N	\N	\N	2026-07-09 13:08:02.710491+00	2026-07-09 13:08:02.710502+00	\N
851	1	4PBA03290085	00b09889-48e2541c-d9b42a3e	KIT4033340327FH	\N	1	\N	\N	\N	2026-07-09 13:08:02.734316+00	2026-07-09 13:08:02.73433+00	\N
853	1	4PBA03299259	10288594-01c2151c-18d762c3	KIT40334220929Z	\N	1	\N	\N	\N	2026-07-09 13:08:02.773651+00	2026-07-09 13:08:02.773666+00	\N
854	1	4PBA03290058	0080180a-8000191c-183f37ad	KIT403334067GZT	\N	1	\N	\N	\N	2026-07-09 13:08:02.797591+00	2026-07-09 13:08:02.797604+00	\N
855	1	4PBA03290288	50a09719-45e22c1c-592445b4	KIT403334181DJS	\N	1	\N	\N	\N	2026-07-09 13:08:02.822335+00	2026-07-09 13:08:02.822347+00	\N
857	1	4PBA03290074	20680f09-c751551c-d940b56d	KIT40333404395G	\N	1	\N	\N	\N	2026-07-09 13:08:02.858287+00	2026-07-09 13:08:02.8583+00	\N
858	1	4PBA03290112	30b09f88-49e2541c-995854c5	KIT403334068VWD	\N	1	\N	\N	\N	2026-07-09 13:08:02.882348+00	2026-07-09 13:08:02.88236+00	\N
860	1	4PBA03294713	20188a92-49e2541c-9964a8aa	KIT403337921QX7	\N	1	\N	\N	\N	2026-07-09 13:08:02.922377+00	2026-07-09 13:08:02.922393+00	\N
861	1	4PBA03328641GKN	00500103-02f0541c-d97015b1	KIT40337168959G	\N	1	\N	\N	\N	2026-07-09 13:08:02.942375+00	2026-07-09 13:08:02.942389+00	\N
862	1	4PBA03299283	10c88514-07a1281c-5990f274	KIT403342206CVD	\N	1	\N	\N	\N	2026-07-09 13:08:02.966365+00	2026-07-09 13:08:02.966378+00	\N
863	1	4PBA03290233	2068a102-c751551c-d9c0e2cd	KIT403334148FBG	\N	1	\N	\N	\N	2026-07-09 13:08:02.99035+00	2026-07-09 13:08:02.990364+00	\N
864	1	4PBA03299281	20201d14-49e2541c-9960b5e6	KIT403342211NZB	\N	1	\N	\N	\N	2026-07-09 13:08:03.018377+00	2026-07-09 13:08:03.018392+00	\N
865	1	4PBA03290100	1090148e-03c01c1c-185fb131	KIT403334070GDX	\N	1	\N	\N	\N	2026-07-09 13:08:03.032528+00	2026-07-09 13:08:03.032539+00	\N
867	1	4PBA03328427QS7	30288819-01f0541c-d9e8e464	KIT4033716807VG	\N	1	\N	\N	\N	2026-07-09 13:08:03.077831+00	2026-07-09 13:08:03.077843+00	\N
868	1	4PBA03328626VJC	30208889-82a13d1c-99b4083c	KIT4033717192BN	\N	1	\N	\N	\N	2026-07-09 13:08:03.082627+00	2026-07-09 13:08:03.082638+00	\N
869	1	4PBA033313086CP	30280509-01f0541c-d9687583	KIT403374425MW9	\N	1	\N	\N	\N	2026-07-09 13:08:03.093952+00	2026-07-09 13:08:03.093962+00	\N
870	1	4PBA03290283	4028068e-45e22c1c-59bc30aa	KIT403334172CNB	\N	1	\N	\N	\N	2026-07-09 13:08:03.107453+00	2026-07-09 13:08:03.107467+00	\N
871	1	4PBA033285812HR	50188281-86c15c1c-d9e802da	KIT403371676X2V	\N	1	\N	\N	\N	2026-07-09 13:08:03.116811+00	2026-07-09 13:08:03.116824+00	\N
873	1	4PBA03295681	50980a20-45e22c1c-59a44aef	KIT403338898SP6	\N	1	\N	\N	\N	2026-07-09 13:08:03.128458+00	2026-07-09 13:08:03.128469+00	\N
874	1	4PBA03299244	0068829b-c751551c-d9c06369	KIT403342228BH8	\N	1	\N	\N	\N	2026-07-09 13:08:03.134722+00	2026-07-09 13:08:03.134735+00	\N
875	1	4PBA03328547VND	20781c08-01c2151c-18c7bac3	KIT403371684RTD	\N	1	\N	\N	\N	2026-07-09 13:08:03.138696+00	2026-07-09 13:08:03.138707+00	\N
876	1	4PBA03290142	00c09714-c751551c-d930b318	KIT403334065N6F	\N	1	\N	\N	\N	2026-07-09 13:08:03.142714+00	2026-07-09 13:08:03.142724+00	\N
877	1	4PBA03290218	2068878b-c751551c-d94074ed	KIT4033341649JR	\N	1	\N	\N	\N	2026-07-09 13:08:03.146646+00	2026-07-09 13:08:03.146655+00	\N
878	1	4PBA033314086WJ	50200b07-45e22c1c-593c659d	KIT403374404DPC	\N	1	\N	\N	\N	2026-07-09 13:08:03.150903+00	2026-07-09 13:08:03.150914+00	\N
879	1	4PBA03290281	3028058f-45e22c1c-593c413e	KIT4033341752R4	\N	1	\N	\N	\N	2026-07-09 13:08:03.157282+00	2026-07-09 13:08:03.157292+00	\N
880	1	4PBA03299294	10400606-45e22c1c-593880ab	KIT403342194JMV	\N	1	\N	\N	\N	2026-07-09 13:08:03.161332+00	2026-07-09 13:08:03.161341+00	\N
881	1	4PBA03290223	10b09d86-49e2541c-99d813c7	KIT4033341987CM	\N	1	\N	\N	\N	2026-07-09 13:08:03.165657+00	2026-07-09 13:08:03.165667+00	\N
882	1	4PBA033286559JP	40181385-86c15c1c-d96834da	KIT403371734KQX	\N	1	\N	\N	\N	2026-07-09 13:08:03.170105+00	2026-07-09 13:08:03.170118+00	\N
883	1	4PBA03290235	30689f01-c751551c-d9c0b2b3	KIT403334152S9R	\N	1	\N	\N	\N	2026-07-09 13:08:03.174655+00	2026-07-09 13:08:03.174666+00	\N
884	1	4PBA033286354VS	30200309-45e22c1c-593c7595	KIT403371710FTF	\N	1	\N	\N	\N	2026-07-09 13:08:03.178776+00	2026-07-09 13:08:03.178786+00	\N
885	1	4PBA03290212	10c09015-c751551c-d9b0b3a8	KIT4033341679JN	\N	1	\N	\N	\N	2026-07-09 13:08:03.185214+00	2026-07-09 13:08:03.185224+00	\N
886	1	4PBA03295630	50888b9e-0720721b-988eb63a	KIT403338890KS4	\N	1	\N	\N	\N	2026-07-09 13:08:03.193622+00	2026-07-09 13:08:03.193635+00	\N
887	1	4PBA03295709	50889708-c751551c-d9388ba7	KIT403338884M4D	\N	1	\N	\N	\N	2026-07-09 13:08:03.197795+00	2026-07-09 13:08:03.197806+00	\N
888	1	4PBA03290232	50c80a8e-03c01c1c-185312c7	KIT403334179PBD	\N	1	\N	\N	\N	2026-07-09 13:08:03.204709+00	2026-07-09 13:08:03.204721+00	\N
889	1	4PBA03295641	20988723-c191891b-985ad994	KIT403338865DWM	\N	1	\N	\N	\N	2026-07-09 13:08:03.210287+00	2026-07-09 13:08:03.210299+00	\N
890	1	4PBA03295693	0018009b-49e2541c-99e44815	KIT403338901T8X	\N	1	\N	\N	\N	2026-07-09 13:08:03.216755+00	2026-07-09 13:08:03.216769+00	\N
891	1	4PBA03328632JD4	40202006-01f0541c-d9e81a8a	KIT4033717167BC	\N	1	\N	\N	\N	2026-07-09 13:08:03.223221+00	2026-07-09 13:08:03.223232+00	\N
892	1	4PBA03290069	00c08d1e-c751551c-d9307386	KIT403334041R5K	\N	1	\N	\N	\N	2026-07-09 13:08:03.229516+00	2026-07-09 13:08:03.229527+00	\N
893	1	4PBA03290211	00b80d89-c751551c-d9304946	KIT403334168PN8	\N	1	\N	\N	\N	2026-07-09 13:08:03.233653+00	2026-07-09 13:08:03.233663+00	\N
895	1	4PBA03290221	50b09988-49e2541c-99d8330f	KIT403334155CNH	\N	1	\N	\N	\N	2026-07-09 13:08:03.241589+00	2026-07-09 13:08:03.241596+00	\N
897	1	4PBA03290236	30981c92-c7e13c1c-999c990f	KIT403334146VTJ	\N	1	\N	\N	\N	2026-07-09 13:08:03.249752+00	2026-07-09 13:08:03.24976+00	\N
898	1	4PBA03290292	40688402-c751551c-d9407470	KIT403334171K7S	\N	1	\N	\N	\N	2026-07-09 13:08:03.254089+00	2026-07-09 13:08:03.254097+00	\N
899	1	4PBA03295671	2030a201-c7e13c1c-991c83de	KIT4033388947SN	\N	1	\N	\N	\N	2026-07-09 13:08:03.257818+00	2026-07-09 13:08:03.257825+00	\N
900	1	4PBA03328627X7N	30200297-01f0541c-d9689965	KIT403371735K7G	\N	1	\N	\N	\N	2026-07-09 13:08:03.261432+00	2026-07-09 13:08:03.261438+00	\N
901	1	4PBA03328910HRT	30201c0d-82a13d1c-99346a36	KIT403371936GRV	\N	1	\N	\N	\N	2026-07-09 13:08:03.265084+00	2026-07-09 13:08:03.26509+00	\N
902	1	4PBA03290220	20a01d84-45e22c1c-59a4e895	KIT403334151J9Q	\N	1	\N	\N	\N	2026-07-09 13:08:03.485026+00	2026-07-09 13:08:03.485037+00	\N
903	1	4PBA03299261	00680a9a-c751551c-d94094ea	KIT403342225QD8	\N	1	\N	\N	\N	2026-07-09 13:08:03.497262+00	2026-07-09 13:08:03.497272+00	\N
904	1	4PBA03290276	00908e0f-45e22c1c-59281259	KIT403334195W4W	\N	1	\N	\N	\N	2026-07-09 13:08:03.500962+00	2026-07-09 13:08:03.500972+00	\N
905	1	4PBA03299269	50208212-49e2541c-9960d35c	KIT4033422186XC	\N	1	\N	\N	\N	2026-07-09 13:08:03.504712+00	2026-07-09 13:08:03.504718+00	\N
906	1	4PBA03299184	1090081c-03c01c1c-18dff03c	KIT403342187R4M	\N	1	\N	\N	\N	2026-07-09 13:08:03.508555+00	2026-07-09 13:08:03.508565+00	\N
907	1	4PBA03290239	40c09117-c751551c-d930b30a	KIT4033341432B4	\N	1	\N	\N	\N	2026-07-09 13:08:03.512502+00	2026-07-09 13:08:03.512509+00	\N
908	1	4PBA03290138	5028818f-45e22c1c-593cf071	KIT40333406267W	\N	1	\N	\N	\N	2026-07-09 13:08:03.516607+00	2026-07-09 13:08:03.516616+00	\N
909	1	4PBA03290105	40c00720-c751551c-d9b0a415	KIT403334073VJ5	\N	1	\N	\N	\N	2026-07-09 13:08:03.520326+00	2026-07-09 13:08:03.520334+00	\N
910	1	4PBA0333139546X	10889201-84c0501c-d9a849d7	KIT40337441676B	\N	1	\N	\N	\N	2026-07-09 13:08:03.526775+00	2026-07-09 13:08:03.526785+00	\N
911	1	4PBA03290271	4058911f-c751551c-d940ab31	KIT403334191HMK	\N	1	\N	\N	\N	2026-07-09 13:08:03.530608+00	2026-07-09 13:08:03.530615+00	\N
912	1	4PBA03287256	10502189-c751551c-d9c4c5e6	KIT4033421916QT	\N	1	\N	\N	\N	2026-07-09 13:08:03.534284+00	2026-07-09 13:08:03.53429+00	\N
913	1	4PBA03290051	00588d1c-c751551c-d9409b95	KIT403334039WDR	\N	1	\N	\N	\N	2026-07-09 13:08:03.537862+00	2026-07-09 13:08:03.537869+00	\N
914	1	4PBA03328577KM2	30281b16-01f0541c-d968d692	KIT403371679CNF	\N	1	\N	\N	\N	2026-07-09 13:08:03.541345+00	2026-07-09 13:08:03.541351+00	\N
915	1	4PBA03290040	20901097-03c01c1c-185fd1b9	KIT403334075TQX	\N	1	\N	\N	\N	2026-07-09 13:08:03.544982+00	2026-07-09 13:08:03.54499+00	\N
916	1	4PBA03328693GB4	10280916-01f0541c-d9e8054c	KIT403371730D5Q	\N	1	\N	\N	\N	2026-07-09 13:08:03.550532+00	2026-07-09 13:08:03.550539+00	\N
918	1	4PBA033286059KD	40202187-82a13d1c-99342a87	KIT403371729XGX	\N	1	\N	\N	\N	2026-07-09 13:08:03.558063+00	2026-07-09 13:08:03.558072+00	\N
919	1	4PBA03328610JGK	50389998-02f0541c-d9f4e3b9	KIT403371726TFF	\N	1	\N	\N	\N	2026-07-09 13:08:03.562695+00	2026-07-09 13:08:03.562703+00	\N
920	1	4PBA03290121	20a01b12-c7e13c1c-999ce53a	KIT403334080QHC	\N	1	\N	\N	\N	2026-07-09 13:08:03.566419+00	2026-07-09 13:08:03.566428+00	\N
921	1	4PBA03328682CZH	40200709-45e22c1c-593c7595	KIT403371739M7H	\N	1	\N	\N	\N	2026-07-09 13:08:03.570147+00	2026-07-09 13:08:03.570155+00	\N
922	1	4PBA03297824	4018079f-49e2541c-996449c5	KIT403340913797	\N	1	\N	\N	\N	2026-07-09 13:08:03.573907+00	2026-07-09 13:08:03.573916+00	\N
923	1	4PBA03297887	5020170d-49e2541c-99e0c428	KIT403340934PBB	\N	1	\N	\N	\N	2026-07-09 13:08:03.582533+00	2026-07-09 13:08:03.582548+00	\N
924	1	4PBA03297936	50380c21-c7e13c1c-999c91d0	KIT4033409404B2	\N	1	\N	\N	\N	2026-07-09 13:08:03.586611+00	2026-07-09 13:08:03.586621+00	\N
925	1	4PBA03297939	50789990-c751551c-d93cb73c	KIT403340932ZK7	\N	1	\N	\N	\N	2026-07-09 13:08:03.5906+00	2026-07-09 13:08:03.590611+00	\N
926	1	4PBA03297918	00380123-c7e13c1c-991ca1c4	KIT403340929QB7	\N	1	\N	\N	\N	2026-07-09 13:08:03.594486+00	2026-07-09 13:08:03.594495+00	\N
927	1	4PBA03297926	10a09b89-c751551c-d9b44715	KIT403340928HPX	\N	1	\N	\N	\N	2026-07-09 13:08:03.598344+00	2026-07-09 13:08:03.598353+00	\N
928	1	4PBA03297819	0068828a-c751551c-d9c0a37d	KIT403340912ZCM	\N	1	\N	\N	\N	2026-07-09 13:08:03.602231+00	2026-07-09 13:08:03.602241+00	\N
929	1	4PBA03297925	30900418-03c01c1c-18dfd004	KIT4033409229WK	\N	1	\N	\N	\N	2026-07-09 13:08:03.606038+00	2026-07-09 13:08:03.606048+00	\N
930	1	4PBA03297907	50a01989-c751551c-d9347abc	KIT4033409607MW	\N	1	\N	\N	\N	2026-07-09 13:08:03.609865+00	2026-07-09 13:08:03.609874+00	\N
931	1	4PBA03297905	50a0810a-c751551c-d9b4684c	KIT403340957RNV	\N	1	\N	\N	\N	2026-07-09 13:08:03.613519+00	2026-07-09 13:08:03.613526+00	\N
932	1	4PBA03297894	10a08405-c751551c-d9b4887d	KIT403340927N25	\N	1	\N	\N	\N	2026-07-09 13:08:03.617198+00	2026-07-09 13:08:03.617206+00	\N
933	1	4PBA03297702	40a08488-c751551c-d9b44821	KIT403340714Q4C	\N	1	\N	\N	\N	2026-07-09 13:08:03.620844+00	2026-07-09 13:08:03.620852+00	\N
934	1	4PBA03297917	40388f20-c7e13c1c-991c307a	KIT403340939SD2	\N	1	\N	\N	\N	2026-07-09 13:08:03.624473+00	2026-07-09 13:08:03.624481+00	\N
935	1	4PBA03287030	50789787-00c2151c-181ff7ce	KIT4033305782T4	\N	1	\N	\N	\N	2026-07-09 13:08:03.628318+00	2026-07-09 13:08:03.628327+00	\N
936	1	4PBA03293968	10980703-45e22c1c-59246b60	KIT403337191SJH	\N	1	\N	\N	\N	2026-07-09 13:08:03.632114+00	2026-07-09 13:08:03.632122+00	\N
937	1	4PBA03293976	00a09889-c751551c-d9b43710	KIT4033371824C9	\N	1	\N	\N	\N	2026-07-09 13:08:03.635919+00	2026-07-09 13:08:03.635927+00	\N
938	1	4PBA03286925	40689c94-c751551c-d9c07282	KIT403330414B9R	\N	1	\N	\N	\N	2026-07-09 13:08:03.639633+00	2026-07-09 13:08:03.63964+00	\N
939	1	4PBA03299063	00200d14-49e2541c-996044ce	KIT403342083GKF	\N	1	\N	\N	\N	2026-07-09 13:08:03.643379+00	2026-07-09 13:08:03.643388+00	\N
940	1	4PBA03293916	50c01618-c7e13c1c-9918d158	KIT4033371866VB	\N	1	\N	\N	\N	2026-07-09 13:08:03.647278+00	2026-07-09 13:08:03.647287+00	\N
941	1	4PBA03293962	30a01b8a-c751551c-d9341ab6	KIT4033371934SW	\N	1	\N	\N	\N	2026-07-09 13:08:03.651152+00	2026-07-09 13:08:03.651161+00	\N
942	1	4PBA03293971	3088a106-c751551c-d938eba9	KIT403337188QFF	\N	1	\N	\N	\N	2026-07-09 13:08:03.654828+00	2026-07-09 13:08:03.654835+00	\N
943	1	4PBA03298775	30800f9a-07a1281c-591ca88f	KIT40334170687V	\N	1	\N	\N	\N	2026-07-09 13:08:03.658547+00	2026-07-09 13:08:03.658554+00	\N
944	1	4PBA03287066	00088c8d-01c2151c-18db0619	KIT403330584R6T	\N	1	\N	\N	\N	2026-07-09 13:08:03.662137+00	2026-07-09 13:08:03.662144+00	\N
945	1	4PBA03298713	20b0941c-48e2541c-d9345b8b	KIT403341725GZ5	\N	1	\N	\N	\N	2026-07-09 13:08:03.665827+00	2026-07-09 13:08:03.665835+00	\N
946	1	4PBA03277447	30100596-08b2441b-185e576f	KIT4033306867GJ	\N	1	\N	\N	\N	2026-07-09 13:08:03.670164+00	2026-07-09 13:08:03.670172+00	\N
947	1	4PBA03283660	30c09417-c7e13c1c-99945b08	KIT403330636XHD	\N	1	\N	\N	\N	2026-07-09 13:08:03.673958+00	2026-07-09 13:08:03.673965+00	\N
948	1	4PBA03277450	1030918a-01c2151c-18530a0d	KIT403330688MP8	\N	1	\N	\N	\N	2026-07-09 13:08:03.677675+00	2026-07-09 13:08:03.677681+00	\N
949	1	4PBA03298748	00900b9c-03c01c1c-185f606a	KIT403341708DHJ	\N	1	\N	\N	\N	2026-07-09 13:08:03.682014+00	2026-07-09 13:08:03.68202+00	\N
950	1	4PBA03263845	40109191-84c0501c-d9ace4ce	KIT403330600B8C	\N	1	\N	\N	\N	2026-07-09 13:08:03.685494+00	2026-07-09 13:08:03.685501+00	\N
951	1	4PBA03262752	4010139d-84c0501c-d9ace602	KIT4033306518TK	\N	1	\N	\N	\N	2026-07-09 13:08:03.689225+00	2026-07-09 13:08:03.689234+00	\N
952	1	4PBA03262531	105886a4-87f1091c-180b4472	KIT403330669P7X	\N	1	\N	\N	\N	2026-07-09 13:08:03.692737+00	2026-07-09 13:08:03.692743+00	\N
953	1	4PBA03283424	10201e8d-c840511c-99ccf3d1	KIT4033306904HF	\N	1	\N	\N	\N	2026-07-09 13:08:03.696172+00	2026-07-09 13:08:03.696178+00	\N
954	1	4PBA03293883	10a0859d-88f1091c-d8ea632d	KIT403337163ZBV	\N	1	\N	\N	\N	2026-07-09 13:08:03.699654+00	2026-07-09 13:08:03.699659+00	\N
955	1	4PBA03264494	5010009e-84c0501c-d9ac15b9	KIT403330603NBS	\N	1	\N	\N	\N	2026-07-09 13:08:03.703145+00	2026-07-09 13:08:03.703151+00	\N
956	1	4PBA03293970	20900484-03c01c1c-18df60d0	KIT4033371832SZ	\N	1	\N	\N	\N	2026-07-09 13:08:03.706663+00	2026-07-09 13:08:03.706669+00	\N
957	1	4PBA03293848	10a08f14-c751551c-d9346879	KIT403337154FHF	\N	1	\N	\N	\N	2026-07-09 13:08:03.710168+00	2026-07-09 13:08:03.710175+00	\N
958	1	4PBA03293910	20181d07-4992211c-5930f3c9	KIT403337158NWK	\N	1	\N	\N	\N	2026-07-09 13:08:03.713656+00	2026-07-09 13:08:03.713663+00	\N
959	1	4PBA03262751	20b89307-01e16d1b-58c639b8	KIT403330641VC5	\N	1	\N	\N	\N	2026-07-09 13:08:03.717022+00	2026-07-09 13:08:03.717027+00	\N
960	1	4PBA03286917	50b08b00-48e2541c-d9b44bd8	KIT403330412WM9	\N	1	\N	\N	\N	2026-07-09 13:08:03.720513+00	2026-07-09 13:08:03.720519+00	\N
961	1	4PBA03293908	40982003-45e22c1c-592880aa	KIT403337155FVB	\N	1	\N	\N	\N	2026-07-09 13:08:03.723977+00	2026-07-09 13:08:03.723984+00	\N
962	1	4PBA03282933	00a88c93-48e2541c-d93834d6	KIT403330633Q25	\N	1	\N	\N	\N	2026-07-09 13:08:03.727445+00	2026-07-09 13:08:03.727451+00	\N
963	1	4PBA03218921	10b09d83-48e2541c-d9b45a61	KIT403264820CG6	\N	1	\N	\N	\N	2026-07-09 13:08:03.731033+00	2026-07-09 13:08:03.73104+00	\N
964	1	4PBA03299170	20208716-c7e13c1c-99a0d0e1	KIT403342071M29	\N	1	\N	\N	\N	2026-07-09 13:08:03.734609+00	2026-07-09 13:08:03.734615+00	\N
965	1	4PBA03263243	2090020e-07a1281c-5998bab1	KIT403330644RK9	\N	1	\N	\N	\N	2026-07-09 13:08:03.738085+00	2026-07-09 13:08:03.738091+00	\N
966	1	4PBA03293901	20880e05-c751551c-d93c81eb	KIT403337175PG5	\N	1	\N	\N	\N	2026-07-09 13:08:03.741571+00	2026-07-09 13:08:03.741577+00	\N
967	1	4PBA03293893	50881704-4992211c-59acebbd	KIT403337172PZH	\N	1	\N	\N	\N	2026-07-09 13:08:03.745146+00	2026-07-09 13:08:03.745153+00	\N
968	1	4PBA03283506	10780992-00c2151c-181f99e2	KIT403330634NH8	\N	1	\N	\N	\N	2026-07-09 13:08:03.748627+00	2026-07-09 13:08:03.748634+00	\N
969	1	4PBA03264544	30881d00-c751551c-d93ca2da	KIT403330605QDB	\N	1	\N	\N	\N	2026-07-09 13:08:03.752222+00	2026-07-09 13:08:03.752227+00	\N
970	1	4PBA03264738	00108b0d-84c0501c-d92c25c1	KIT4033305762M6	\N	1	\N	\N	\N	2026-07-09 13:08:03.755685+00	2026-07-09 13:08:03.755691+00	\N
971	1	4PBA03286908	30c89417-4992211c-59a44263	KIT403330425B9K	\N	1	\N	\N	\N	2026-07-09 13:08:03.759138+00	2026-07-09 13:08:03.759144+00	\N
972	1	4PBA03264612	30101c8b-84c0501c-d9ac4701	KIT403330608DXG	\N	1	\N	\N	\N	2026-07-09 13:08:03.762637+00	2026-07-09 13:08:03.762643+00	\N
973	1	4PBA03264608	20109304-84c0501c-d92c558d	KIT403330609HH6	\N	1	\N	\N	\N	2026-07-09 13:08:03.766271+00	2026-07-09 13:08:03.76628+00	\N
974	1	4PBA03284578	30208a97-49e2541c-99603384	KIT403330689TKQ	\N	1	\N	\N	\N	2026-07-09 13:08:03.769779+00	2026-07-09 13:08:03.769785+00	\N
975	1	4PBA03264766	2098038a-c191891b-985ac91e	KIT4033306186QG	\N	1	\N	\N	\N	2026-07-09 13:08:03.77337+00	2026-07-09 13:08:03.773376+00	\N
976	1	4PBA03263708	50400020-46c0081c-d8aebb5c	KIT403330593PDQ	\N	1	\N	\N	\N	2026-07-09 13:08:03.776939+00	2026-07-09 13:08:03.776946+00	\N
977	1	4PBA03218938	4068091b-c840511c-993c1365	KIT403264813WXZ	\N	1	\N	\N	\N	2026-07-09 13:08:03.780475+00	2026-07-09 13:08:03.780481+00	\N
978	1	4PBA03263699	50789988-00c2151c-181f3779	KIT4033306706C6	\N	1	\N	\N	\N	2026-07-09 13:08:03.783973+00	2026-07-09 13:08:03.783979+00	\N
979	1	4PBA03286906	2098101b-4992211c-59ac9383	KIT403330423NR6	\N	1	\N	\N	\N	2026-07-09 13:08:03.787411+00	2026-07-09 13:08:03.787417+00	\N
980	1	4PBA03298693	4090929c-03c01c1c-18db49d3	KIT403341727X2D	\N	1	\N	\N	\N	2026-07-09 13:08:03.790839+00	2026-07-09 13:08:03.790845+00	\N
981	1	4PBA03293912	00b00d0f-48e2541c-d9b8703e	KIT403337150GTP	\N	1	\N	\N	\N	2026-07-09 13:08:03.79432+00	2026-07-09 13:08:03.794326+00	\N
982	1	4PBA03286922	40b08607-48e2541c-d9b48b91	KIT403330406VJS	\N	1	\N	\N	\N	2026-07-09 13:08:03.797722+00	2026-07-09 13:08:03.797727+00	\N
983	1	4PBA03263660	30b80201-01c2151c-183b3837	KIT4033306602TN	\N	1	\N	\N	\N	2026-07-09 13:08:03.801218+00	2026-07-09 13:08:03.801224+00	\N
984	1	4PBA03263664	30788911-84c0501c-d9ac9667	KIT4033306539KW	\N	1	\N	\N	\N	2026-07-09 13:08:03.804687+00	2026-07-09 13:08:03.804693+00	\N
985	1	4PBA03286995	20c01013-c751551c-d930d5e6	KIT403330431MSV	\N	1	\N	\N	\N	2026-07-09 13:08:03.808186+00	2026-07-09 13:08:03.808193+00	\N
986	1	4PBA03293955	30408719-45e22c1c-593870a6	KIT403337196ZQ6	\N	1	\N	\N	\N	2026-07-09 13:08:03.811698+00	2026-07-09 13:08:03.811705+00	\N
987	1	4PBA03298728	40b0921b-48e2541c-d934eb14	KIT403341723WMG	\N	1	\N	\N	\N	2026-07-09 13:08:03.815194+00	2026-07-09 13:08:03.8152+00	\N
988	1	4PBA03286871	10c08514-c751551c-d93054bc	KIT403330417W2H	\N	1	\N	\N	\N	2026-07-09 13:08:03.818596+00	2026-07-09 13:08:03.818601+00	\N
989	1	4PBA03277484	00b01885-48e2541c-d938e115	KIT4033306819FQ	\N	1	\N	\N	\N	2026-07-09 13:08:03.822004+00	2026-07-09 13:08:03.82201+00	\N
990	1	4PBA03298761	30881d02-c751551c-d93cc20e	KIT403341714FRC	\N	1	\N	\N	\N	2026-07-09 13:08:03.825462+00	2026-07-09 13:08:03.825469+00	\N
991	1	4PBA03299145	30201c14-49e2541c-99605585	KIT403342078ZD6	\N	1	\N	\N	\N	2026-07-09 13:08:03.828871+00	2026-07-09 13:08:03.828877+00	\N
992	1	4PBA03298767	00801987-07a1281c-599c788e	KIT403341709S4Z	\N	1	\N	\N	\N	2026-07-09 13:08:03.832376+00	2026-07-09 13:08:03.832382+00	\N
993	1	4PBA03218953	20600282-49e2541c-995476b7	KIT403264807R47	\N	1	\N	\N	\N	2026-07-09 13:08:03.835809+00	2026-07-09 13:08:03.835814+00	\N
994	1	4PBA03298774	20301086-c7e13c1c-991cb6c8	KIT403341701KHK	\N	1	\N	\N	\N	2026-07-09 13:08:03.839267+00	2026-07-09 13:08:03.839273+00	\N
995	1	4PBA03264770	00100d0e-84c0501c-d9ac464d	KIT4033306175WK	\N	1	\N	\N	\N	2026-07-09 13:08:03.842735+00	2026-07-09 13:08:03.84274+00	\N
996	1	4PBA03293906	5018988d-84c0501c-d9a87b2e	KIT403337164CPC	\N	1	\N	\N	\N	2026-07-09 13:08:03.846196+00	2026-07-09 13:08:03.846201+00	\N
997	1	4PBA03263242	50100aa0-84c0501c-d92c1648	KIT4033306452N4	\N	1	\N	\N	\N	2026-07-09 13:08:03.849705+00	2026-07-09 13:08:03.849712+00	\N
998	1	4PBA03298776	00800d99-07a1281c-591c58e9	KIT403341702GS8	\N	1	\N	\N	\N	2026-07-09 13:08:03.853194+00	2026-07-09 13:08:03.8532+00	\N
999	1	4PBA03293890	20681c8e-c751551c-d9c0b5ea	KIT403337162NQK	\N	1	\N	\N	\N	2026-07-09 13:08:03.856883+00	2026-07-09 13:08:03.85689+00	\N
1000	1	4PBA03293973	20880304-c751551c-d93c2130	KIT403337194XZK	\N	1	\N	\N	\N	2026-07-09 13:08:03.860304+00	2026-07-09 13:08:03.860309+00	\N
1001	1	4PBA03277452	0030018a-01c2151c-1853db30	KIT403330687FK7	\N	1	\N	\N	\N	2026-07-09 13:08:03.863774+00	2026-07-09 13:08:03.86378+00	\N
1002	1	4PBA03262755	20680f88-00c2151c-18231746	KIT403330646S99	\N	1	\N	\N	\N	2026-07-09 13:08:04.083216+00	2026-07-09 13:08:04.083228+00	\N
1003	1	4PBA03298726	40201315-49e2541c-99e0e410	KIT403341722RGX	\N	1	\N	\N	\N	2026-07-09 13:08:04.095118+00	2026-07-09 13:08:04.095126+00	\N
1004	1	4PBA03293957	20889f07-c751551c-d9387b17	KIT40333717865J	\N	1	\N	\N	\N	2026-07-09 13:08:04.098708+00	2026-07-09 13:08:04.098715+00	\N
1005	1	4PBA03264550	50888b01-c751551c-d93c6060	KIT403330607C46	\N	1	\N	\N	\N	2026-07-09 13:08:04.102348+00	2026-07-09 13:08:04.102355+00	\N
1006	1	4PBA03293925	2098959a-c751551c-d9b46b9e	KIT403337142GNF	\N	1	\N	\N	\N	2026-07-09 13:08:04.106043+00	2026-07-09 13:08:04.10605+00	\N
1007	1	4PBA03293941	00408b81-45e22c1c-59b4ab7c	KIT403337184KHQ	\N	1	\N	\N	\N	2026-07-09 13:08:04.109583+00	2026-07-09 13:08:04.109589+00	\N
1008	1	4PBA03286884	40289b85-49e2541c-995c5a70	KIT403330411ZPH	\N	1	\N	\N	\N	2026-07-09 13:08:04.113139+00	2026-07-09 13:08:04.113146+00	\N
1009	1	4PBA03218946	10b08483-48e2541c-d938103c	KIT4032648055XX	\N	1	\N	\N	\N	2026-07-09 13:08:04.116637+00	2026-07-09 13:08:04.116643+00	\N
1010	1	4PBA03218867	40880711-05e1311c-5964069f	KIT403264795R9J	\N	1	\N	\N	\N	2026-07-09 13:08:04.120214+00	2026-07-09 13:08:04.120222+00	\N
1011	1	4PBA03293918	40a0139d-87f1091c-188f0a67	KIT40333715729D	\N	1	\N	\N	\N	2026-07-09 13:08:04.123692+00	2026-07-09 13:08:04.123699+00	\N
1012	1	4PBA03293945	00888b05-c751551c-d93c4090	KIT403337176BF9	\N	1	\N	\N	\N	2026-07-09 13:08:04.127209+00	2026-07-09 13:08:04.127216+00	\N
1013	1	4PBA03286924	00680d93-c751551c-d9c094ae	KIT40333040997N	\N	1	\N	\N	\N	2026-07-09 13:08:04.130733+00	2026-07-09 13:08:04.130739+00	\N
1014	1	4PBA03293880	40189196-49e2541c-996417b3	KIT403337161GFF	\N	1	\N	\N	\N	2026-07-09 13:08:04.134219+00	2026-07-09 13:08:04.134225+00	\N
1015	1	4PBA03293884	20a09514-c751551c-d9b4e712	KIT403337173KXF	\N	1	\N	\N	\N	2026-07-09 13:08:04.137703+00	2026-07-09 13:08:04.137708+00	\N
1016	1	4PBA03263702	40781f08-c840511c-994cc408	KIT403330672NDG	\N	1	\N	\N	\N	2026-07-09 13:08:04.14128+00	2026-07-09 13:08:04.141286+00	\N
1017	1	4PBA03293915	50508da0-c751551c-d944f305	KIT403337153NC2	\N	1	\N	\N	\N	2026-07-09 13:08:04.144731+00	2026-07-09 13:08:04.144737+00	\N
1018	1	4PBA03286980	00c08d14-c751551c-d930a38e	KIT403330429NNP	\N	1	\N	\N	\N	2026-07-09 13:08:04.148184+00	2026-07-09 13:08:04.14819+00	\N
1019	1	4PBA03299074	00900c9d-03c01c1c-185fb09b	KIT403342066SVP	\N	1	\N	\N	\N	2026-07-09 13:08:04.151727+00	2026-07-09 13:08:04.151734+00	\N
1020	1	4PBA03277446	50908201-45e22c1c-59a8e2a9	KIT403330683FC8	\N	1	\N	\N	\N	2026-07-09 13:08:04.155171+00	2026-07-09 13:08:04.155176+00	\N
1021	1	4PBA03283312	0038998e-45e22c1c-59b8b2db	KIT403330640VZX	\N	1	\N	\N	\N	2026-07-09 13:08:04.158637+00	2026-07-09 13:08:04.158643+00	\N
1022	1	4PBA03263690	30788a10-84c0501c-d9ac5682	KIT403330598XS4	\N	1	\N	\N	\N	2026-07-09 13:08:04.16219+00	2026-07-09 13:08:04.162196+00	\N
1023	1	4PBA03264495	30a0a00b-82a13d1c-99ac1b6a	KIT4033306044FJ	\N	1	\N	\N	\N	2026-07-09 13:08:04.165639+00	2026-07-09 13:08:04.165645+00	\N
1024	1	4PBA03263658	50788d09-c840511c-99ccd1c4	KIT4033305925XZ	\N	1	\N	\N	\N	2026-07-09 13:08:04.169152+00	2026-07-09 13:08:04.169159+00	\N
1025	1	4PBA03218928	50b80d09-82a13d1c-992cd0d2	KIT40326481585H	\N	1	\N	\N	\N	2026-07-09 13:08:04.172616+00	2026-07-09 13:08:04.172621+00	\N
1026	1	4PBA03299319	00201615-49e2541c-9960c49a	KIT40334235254D	\N	1	\N	\N	\N	2026-07-09 13:08:04.176079+00	2026-07-09 13:08:04.176085+00	\N
1027	1	4PBA03262756	0028820d-49e2541c-99dcca7e	KIT403330649B6Z	\N	1	\N	\N	\N	2026-07-09 13:08:04.179584+00	2026-07-09 13:08:04.179589+00	\N
1028	1	4PBA03218943	50608e1c-82a13d1c-9928489a	KIT403264804H65	\N	1	\N	\N	\N	2026-07-09 13:08:04.182961+00	2026-07-09 13:08:04.182967+00	\N
1029	1	4PBA03262530	40780709-84c0501c-d9ace748	KIT403330662WRB	\N	1	\N	\N	\N	2026-07-09 13:08:04.18647+00	2026-07-09 13:08:04.186476+00	\N
1030	1	4PBA03218915	1068841b-c840511c-993c7222	KIT40326481647K	\N	1	\N	\N	\N	2026-07-09 13:08:04.189957+00	2026-07-09 13:08:04.189963+00	\N
1031	1	4PBA03262754	3010879f-84c0501c-d9ac6502	KIT403330648VHV	\N	1	\N	\N	\N	2026-07-09 13:08:04.193423+00	2026-07-09 13:08:04.193429+00	\N
1032	1	4PBA03277455	00208d06-c9115d1b-581201dc	KIT403330673S64	\N	1	\N	\N	\N	2026-07-09 13:08:04.198267+00	2026-07-09 13:08:04.198273+00	\N
1033	1	4PBA03218857	20b09583-48e2541c-d934ab49	KIT403264798VBF	\N	1	\N	\N	\N	2026-07-09 13:08:04.201688+00	2026-07-09 13:08:04.201694+00	\N
1034	1	4PBA03263700	50200b98-49e2541c-99e0c33a	KIT403330591QB2	\N	1	\N	\N	\N	2026-07-09 13:08:04.205254+00	2026-07-09 13:08:04.205262+00	\N
1035	1	4PBA03297915	40880707-c751551c-d93c11bc	KIT403340933VHN	\N	1	\N	\N	\N	2026-07-09 13:08:04.208727+00	2026-07-09 13:08:04.208734+00	\N
1036	1	4PBA03297825	50188c9f-49e2541c-996477bf	KIT403340931SPG	\N	1	\N	\N	\N	2026-07-09 13:08:04.212199+00	2026-07-09 13:08:04.212206+00	\N
1037	1	4PBA03293862	40a09c14-c751551c-d9b49784	KIT4033371666G6	\N	1	\N	\N	\N	2026-07-09 13:08:04.215694+00	2026-07-09 13:08:04.2157+00	\N
1038	1	4PBA03218948	30b81a01-82a13d1c-992cc1b4	KIT403264809VKH	\N	1	\N	\N	\N	2026-07-09 13:08:04.219231+00	2026-07-09 13:08:04.219238+00	\N
1039	1	4PBA03297961	10888306-c751551c-d9bc60e1	KIT403340961J2V	\N	1	\N	\N	\N	2026-07-09 13:08:04.222669+00	2026-07-09 13:08:04.222676+00	\N
1040	1	4PBA03286912	30508898-c751551c-d9c4336f	KIT403330408VGM	\N	1	\N	\N	\N	2026-07-09 13:08:04.226082+00	2026-07-09 13:08:04.226088+00	\N
1041	1	4PBA03299158	2090029b-03c01c1c-185f20b9	KIT4033420889PK	\N	1	\N	\N	\N	2026-07-09 13:08:04.229575+00	2026-07-09 13:08:04.229581+00	\N
1042	1	4PBA03263283	00780005-c840511c-994c7217	KIT4033306428HK	\N	1	\N	\N	\N	2026-07-09 13:08:04.233029+00	2026-07-09 13:08:04.233035+00	\N
1043	1	4PBA03286990	10a09d12-45e22c1c-59a444be	KIT403330426DFQ	\N	1	\N	\N	\N	2026-07-09 13:08:04.236434+00	2026-07-09 13:08:04.23644+00	\N
1044	1	4PBA03298750	1090069c-03c01c1c-185f202d	KIT403341716PXS	\N	1	\N	\N	\N	2026-07-09 13:08:04.239847+00	2026-07-09 13:08:04.239853+00	\N
1045	1	4PBA03218947	10b09183-48e2541c-d934ab49	KIT403264800GK4	\N	1	\N	\N	\N	2026-07-09 13:08:04.243327+00	2026-07-09 13:08:04.243333+00	\N
1046	1	4PBA03262678	30789502-00c2151c-189f4769	KIT4033306684P9	\N	1	\N	\N	\N	2026-07-09 13:08:04.246729+00	2026-07-09 13:08:04.246735+00	\N
1047	1	4PBA03299138	40608600-00c2151c-18232b21	KIT403342090TFF	\N	1	\N	\N	\N	2026-07-09 13:08:04.250142+00	2026-07-09 13:08:04.250148+00	\N
1048	1	4PBA03298733	1098849d-c751551c-d938a047	KIT403341703WVC	\N	1	\N	\N	\N	2026-07-09 13:08:04.253565+00	2026-07-09 13:08:04.253571+00	\N
1049	1	4PBA03298753	00801799-07a1281c-591cb817	KIT4033417175HK	\N	1	\N	\N	\N	2026-07-09 13:08:04.256968+00	2026-07-09 13:08:04.256974+00	\N
1050	1	4PBA03298757	50302287-c7e13c1c-991cc66a	KIT403341726C8R	\N	1	\N	\N	\N	2026-07-09 13:08:04.260314+00	2026-07-09 13:08:04.26032+00	\N
1051	1	4PBA03298766	10b08524-48e2541c-d9b43b87	KIT403341711Q55	\N	1	\N	\N	\N	2026-07-09 13:08:04.263799+00	2026-07-09 13:08:04.263806+00	\N
1052	1	4PBA03299161	40088587-01c2151c-185b1795	KIT403342086WS2	\N	1	\N	\N	\N	2026-07-09 13:08:04.267229+00	2026-07-09 13:08:04.267235+00	\N
1053	1	4PBA03298768	20b8881d-07a1281c-5914a05d	KIT403341730XGM	\N	1	\N	\N	\N	2026-07-09 13:08:04.270673+00	2026-07-09 13:08:04.270679+00	\N
1054	1	4PBA03293904	30909490-c7e13c1c-991ceb1e	KIT4033371408WN	\N	1	\N	\N	\N	2026-07-09 13:08:04.274198+00	2026-07-09 13:08:04.274205+00	\N
1055	1	4PBA03298772	00308285-c7e13c1c-991c24ab	KIT403341718R8S	\N	1	\N	\N	\N	2026-07-09 13:08:04.277596+00	2026-07-09 13:08:04.277602+00	\N
1056	1	4PBA03263765	50280181-49e2541c-995c9b2a	KIT403330597GNP	\N	1	\N	\N	\N	2026-07-09 13:08:04.281085+00	2026-07-09 13:08:04.281091+00	\N
1057	1	4PBA03298677	2088a001-c751551c-d938db7a	KIT403341729TZD	\N	1	\N	\N	\N	2026-07-09 13:08:04.284609+00	2026-07-09 13:08:04.284615+00	\N
1058	1	4PBA03264576	20881197-c751551c-d9bcd1aa	KIT403330614Z54	\N	1	\N	\N	\N	2026-07-09 13:08:04.288129+00	2026-07-09 13:08:04.288139+00	\N
1059	1	4PBA03298723	00a09a11-c751551c-d934c76e	KIT4033417059HF	\N	1	\N	\N	\N	2026-07-09 13:08:04.291837+00	2026-07-09 13:08:04.291844+00	\N
1060	1	4PBA03286854	4018080a-01c2151c-18d77bda	KIT403330413Q2C	\N	1	\N	\N	\N	2026-07-09 13:08:04.295396+00	2026-07-09 13:08:04.295403+00	\N
1061	1	4PBA03298752	40800689-07a1281c-599c47cd	KIT403341724VPN	\N	1	\N	\N	\N	2026-07-09 13:08:04.299002+00	2026-07-09 13:08:04.299009+00	\N
1062	1	4PBA03293944	20888904-c751551c-d93cb0da	KIT4033371802J2	\N	1	\N	\N	\N	2026-07-09 13:08:04.302778+00	2026-07-09 13:08:04.302785+00	\N
1063	1	4PBA03298751	20a805a4-48e2541c-d9b83571	KIT403341715D8W	\N	1	\N	\N	\N	2026-07-09 13:08:04.306444+00	2026-07-09 13:08:04.306452+00	\N
1064	1	4PBA03293817	5020171b-c7e13c1c-99a0c149	KIT403337143FH7	\N	1	\N	\N	\N	2026-07-09 13:08:04.310199+00	2026-07-09 13:08:04.310206+00	\N
1065	1	4PBA03293958	40889e06-c751551c-d9383ba9	KIT403337185PMM	\N	1	\N	\N	\N	2026-07-09 13:08:04.313845+00	2026-07-09 13:08:04.313853+00	\N
1066	1	4PBA03293969	3098960d-45e22c1c-5924595f	KIT403337190CZ8	\N	1	\N	\N	\N	2026-07-09 13:08:04.317575+00	2026-07-09 13:08:04.317583+00	\N
1067	1	4PBA03293919	00100094-82a13d1c-993835b9	KIT4033371957HR	\N	1	\N	\N	\N	2026-07-09 13:08:04.321233+00	2026-07-09 13:08:04.321241+00	\N
1068	1	4PBA03262748	30980f92-03220e1c-18370992	KIT4033306657VQ	\N	1	\N	\N	\N	2026-07-09 13:08:04.324883+00	2026-07-09 13:08:04.32489+00	\N
1069	1	4PBA03298746	50300a87-c7e13c1c-991ca568	KIT4033417072SF	\N	1	\N	\N	\N	2026-07-09 13:08:04.32862+00	2026-07-09 13:08:04.328627+00	\N
1070	1	4PBA03262746	50b89a07-01e16d1b-58c6d864	KIT403330664FH7	\N	1	\N	\N	\N	2026-07-09 13:08:04.332439+00	2026-07-09 13:08:04.332447+00	\N
1071	1	4PBA03263689	40789b11-84c0501c-d9ac95d7	KIT403330657T7S	\N	1	\N	\N	\N	2026-07-09 13:08:04.336127+00	2026-07-09 13:08:04.336134+00	\N
1072	1	4PBA03277445	10280683-49e2541c-99dc4b38	KIT403330685Q9P	\N	1	\N	\N	\N	2026-07-09 13:08:04.339809+00	2026-07-09 13:08:04.339817+00	\N
1073	1	4PBA03286997	4080069e-45b2291c-598c2216	KIT403330432PJK	\N	1	\N	\N	\N	2026-07-09 13:08:04.3435+00	2026-07-09 13:08:04.343508+00	\N
1074	1	4PBA03264496	20781c11-82a13d1c-9938b65f	KIT403330602D29	\N	1	\N	\N	\N	2026-07-09 13:08:04.347056+00	2026-07-09 13:08:04.347062+00	\N
1075	1	4PBA03286926	20681a93-c751551c-d9c0555d	KIT403330410TSQ	\N	1	\N	\N	\N	2026-07-09 13:08:04.350558+00	2026-07-09 13:08:04.350564+00	\N
1076	1	4PBA03263247	40b89b00-01c2151c-183b075c	KIT403330650SKG	\N	1	\N	\N	\N	2026-07-09 13:08:04.354063+00	2026-07-09 13:08:04.35407+00	\N
1077	1	4PBA03277463	30201199-c840511c-99cc6364	KIT403330674DQD	\N	1	\N	\N	\N	2026-07-09 13:08:04.357594+00	2026-07-09 13:08:04.3576+00	\N
1078	1	4PBA03218940	5018198a-01c2151c-18db70a8	KIT4032648087BB	\N	1	\N	\N	\N	2026-07-09 13:08:04.361072+00	2026-07-09 13:08:04.361078+00	\N
1079	1	4PBA03287055	50b80c90-c751551c-d930d924	KIT403330579F46	\N	1	\N	\N	\N	2026-07-09 13:08:04.364522+00	2026-07-09 13:08:04.364528+00	\N
1080	1	4PBA03299167	50808c07-07a1281c-599c6629	KIT403342076SS9	\N	1	\N	\N	\N	2026-07-09 13:08:04.368009+00	2026-07-09 13:08:04.368015+00	\N
1081	1	4PBA03299139	10402001-45e22c1c-59b8017b	KIT40334208024H	\N	1	\N	\N	\N	2026-07-09 13:08:04.371451+00	2026-07-09 13:08:04.371457+00	\N
1082	1	4PBA03277464	40c88489-45b2291c-187f42af	KIT40333067584Q	\N	1	\N	\N	\N	2026-07-09 13:08:04.374921+00	2026-07-09 13:08:04.374926+00	\N
1083	1	4PBA03218918	0060018a-49e2541c-9954061e	KIT403264818TV6	\N	1	\N	\N	\N	2026-07-09 13:08:04.378452+00	2026-07-09 13:08:04.378458+00	\N
1084	1	4PBA03277461	00080a04-01c2151c-18db87dd	KIT403330677NHV	\N	1	\N	\N	\N	2026-07-09 13:08:04.381998+00	2026-07-09 13:08:04.382003+00	\N
1085	1	4PBA03218810	30981d0a-82a13d1c-99b0bbda	KIT403264799B67	\N	1	\N	\N	\N	2026-07-09 13:08:04.385556+00	2026-07-09 13:08:04.385562+00	\N
1086	1	4PBA03299144	50801784-07a1281c-599c4828	KIT403342082QGD	\N	1	\N	\N	\N	2026-07-09 13:08:04.38915+00	2026-07-09 13:08:04.389157+00	\N
1087	1	4PBA03282519	30388986-45e22c1c-5938e4e4	KIT403330632GR8	\N	1	\N	\N	\N	2026-07-09 13:08:04.392666+00	2026-07-09 13:08:04.392672+00	\N
1088	1	4PBA03293897	00288d03-49e2541c-995c6ae2	KIT403337159XTV	\N	1	\N	\N	\N	2026-07-09 13:08:04.39615+00	2026-07-09 13:08:04.396157+00	\N
1089	1	4PBA03299150	20201a0b-c7e13c1c-992092cc	KIT4033420734ZX	\N	1	\N	\N	\N	2026-07-09 13:08:04.399715+00	2026-07-09 13:08:04.399722+00	\N
1090	1	4PBA03293907	30c09499-45b2291c-18ff659d	KIT40333716028B	\N	1	\N	\N	\N	2026-07-09 13:08:04.403172+00	2026-07-09 13:08:04.403178+00	\N
1091	1	4PBA03293909	30180e08-4992211c-5930a23a	KIT403337152N22	\N	1	\N	\N	\N	2026-07-09 13:08:04.406803+00	2026-07-09 13:08:04.40681+00	\N
1092	1	4PBA03283522	00608b15-03220e1c-183f3bcc	KIT403330635X9V	\N	1	\N	\N	\N	2026-07-09 13:08:04.41099+00	2026-07-09 13:08:04.411+00	\N
1093	1	4PBA03264597	5028161a-49e2541c-996030e9	KIT403330611CPG	\N	1	\N	\N	\N	2026-07-09 13:08:04.415225+00	2026-07-09 13:08:04.415235+00	\N
1094	1	4PBA03286907	50c8198a-4992211c-59a4f4d2	KIT4033304229XT	\N	1	\N	\N	\N	2026-07-09 13:08:04.419286+00	2026-07-09 13:08:04.419296+00	\N
1095	1	4PBA03218613	30888812-05e1311c-59e4d542	KIT403264571VP4	\N	1	\N	\N	\N	2026-07-09 13:08:04.423453+00	2026-07-09 13:08:04.423463+00	\N
1096	1	4PBA03299082	20081c87-01c2151c-185b9909	KIT403342065P8B	\N	1	\N	\N	\N	2026-07-09 13:08:04.427854+00	2026-07-09 13:08:04.427868+00	\N
1097	1	4PBA03283154	50600012-03220e1c-18bfbbd8	KIT403330637RWN	\N	1	\N	\N	\N	2026-07-09 13:08:04.432063+00	2026-07-09 13:08:04.432074+00	\N
1098	1	4PBA03293885	00a09716-c751551c-d9b4c788	KIT403337168Z6J	\N	1	\N	\N	\N	2026-07-09 13:08:04.436106+00	2026-07-09 13:08:04.436116+00	\N
1099	1	4PBA03263703	30780f8d-c840511c-99cc331c	KIT403330595Z96	\N	1	\N	\N	\N	2026-07-09 13:08:04.440225+00	2026-07-09 13:08:04.440236+00	\N
1100	1	4PBA03218880	50608e8a-49e2541c-99541561	KIT4032648175ZH	\N	1	\N	\N	\N	2026-07-09 13:08:04.444277+00	2026-07-09 13:08:04.444288+00	\N
1101	1	4PBA03262664	00789819-84c0501c-d9ac6533	KIT403330671SQT	\N	1	\N	\N	\N	2026-07-09 13:08:04.448335+00	2026-07-09 13:08:04.448345+00	\N
1102	1	4PBA03293927	30881a11-c751551c-d93c2284	KIT4033371519N4	\N	1	\N	\N	\N	2026-07-09 13:08:04.670982+00	2026-07-09 13:08:04.670996+00	\N
1103	1	4PBA03299072	40b80609-01e16d1b-58460a23	KIT403342067DMP	\N	1	\N	\N	\N	2026-07-09 13:08:04.683619+00	2026-07-09 13:08:04.683632+00	\N
1104	1	4PBA03277448	20b00584-48e2541c-d9b810a6	KIT403330684T6Q	\N	1	\N	\N	\N	2026-07-09 13:08:04.687828+00	2026-07-09 13:08:04.687839+00	\N
1105	1	4PBA03293888	20908903-03c01c1c-185f6230	KIT403337156HRV	\N	1	\N	\N	\N	2026-07-09 13:08:04.692111+00	2026-07-09 13:08:04.692122+00	\N
1106	1	4PBA03283340	10989b14-03220e1c-18b756e3	KIT403330639X7H	\N	1	\N	\N	\N	2026-07-09 13:08:04.695908+00	2026-07-09 13:08:04.695914+00	\N
1107	1	4PBA03218935	00b81700-82a13d1c-99ac50c1	KIT403264819CF8	\N	1	\N	\N	\N	2026-07-09 13:08:04.69933+00	2026-07-09 13:08:04.699336+00	\N
1108	1	4PBA03282991	50c8010f-4992211c-59a47365	KIT403330643QTT	\N	1	\N	\N	\N	2026-07-09 13:08:04.702772+00	2026-07-09 13:08:04.702778+00	\N
1109	1	4PBA03299067	1090159c-03c01c1c-185f2182	KIT4033420696HB	\N	1	\N	\N	\N	2026-07-09 13:08:04.706341+00	2026-07-09 13:08:04.706347+00	\N
1110	1	4PBA03293921	20c0899d-03c01c1c-18537617	KIT403337146CVK	\N	1	\N	\N	\N	2026-07-09 13:08:04.709881+00	2026-07-09 13:08:04.709887+00	\N
1111	1	4PBA03264572	50280b18-49e2541c-99dceba5	KIT403330615C2G	\N	1	\N	\N	\N	2026-07-09 13:08:04.713472+00	2026-07-09 13:08:04.713478+00	\N
1112	1	4PBA03262747	40b89b0a-01e16d1b-58c6386f	KIT4033306667QK	\N	1	\N	\N	\N	2026-07-09 13:08:04.716907+00	2026-07-09 13:08:04.716913+00	\N
1113	1	4PBA03264659	40881599-c751551c-d9bcc1c2	KIT403330573X6Q	\N	1	\N	\N	\N	2026-07-09 13:08:04.720386+00	2026-07-09 13:08:04.720392+00	\N
1114	1	4PBA03293858	40c81f90-45b2291c-187f5499	KIT40333716745M	\N	1	\N	\N	\N	2026-07-09 13:08:04.7238+00	2026-07-09 13:08:04.723806+00	\N
1115	1	4PBA03218941	40b81305-01e16d1b-5846bbd5	KIT403264801FGR	\N	1	\N	\N	\N	2026-07-09 13:08:04.727185+00	2026-07-09 13:08:04.727191+00	\N
1116	1	4PBA03298689	00989a01-c191891b-985a7703	KIT403341710Q6Z	\N	1	\N	\N	\N	2026-07-09 13:08:04.73069+00	2026-07-09 13:08:04.730696+00	\N
1117	1	4PBA03299134	20908a9c-03c01c1c-18dbfadc	KIT4033420799M6	\N	1	\N	\N	\N	2026-07-09 13:08:04.734072+00	2026-07-09 13:08:04.734077+00	\N
1118	1	4PBA03293902	2018038a-84c0501c-d9ace16c	KIT403337169J68	\N	1	\N	\N	\N	2026-07-09 13:08:04.737471+00	2026-07-09 13:08:04.737477+00	\N
1119	1	4PBA03299153	00b08c1b-48e2541c-d9345b1f	KIT403342081V9V	\N	1	\N	\N	\N	2026-07-09 13:08:04.740885+00	2026-07-09 13:08:04.740891+00	\N
1120	1	4PBA03293895	30c8948f-45b2291c-18ff211a	KIT403337144KP9	\N	1	\N	\N	\N	2026-07-09 13:08:04.744277+00	2026-07-09 13:08:04.744283+00	\N
1121	1	4PBA03264753	50288c17-49e2541c-99dc5acc	KIT403330577X2V	\N	1	\N	\N	\N	2026-07-09 13:08:04.747729+00	2026-07-09 13:08:04.747735+00	\N
1122	1	4PBA03297886	10a885a4-48e2541c-d9b8a469	KIT40334095692J	\N	1	\N	\N	\N	2026-07-09 13:08:04.751207+00	2026-07-09 13:08:04.751213+00	\N
1123	1	4PBA03286913	2088951c-45b2291c-59880919	KIT403330420S2C	\N	1	\N	\N	\N	2026-07-09 13:08:04.75459+00	2026-07-09 13:08:04.754597+00	\N
1124	1	4PBA03293961	2070951b-c751551c-d93c9bc7	KIT4033371799HJ	\N	1	\N	\N	\N	2026-07-09 13:08:04.757981+00	2026-07-09 13:08:04.757988+00	\N
1125	1	4PBA03299080	0020190a-c7e13c1c-992002b4	KIT403342070VDQ	\N	1	\N	\N	\N	2026-07-09 13:08:04.761449+00	2026-07-09 13:08:04.761454+00	\N
1126	1	4PBA03299147	20209513-49e2541c-99e06230	KIT4033420914JG	\N	1	\N	\N	\N	2026-07-09 13:08:04.768484+00	2026-07-09 13:08:04.768491+00	\N
1127	1	4PBA03218939	50b81906-01e16d1b-58c64b90	KIT403264814RDC	\N	1	\N	\N	\N	2026-07-09 13:08:04.771887+00	2026-07-09 13:08:04.771893+00	\N
1128	1	4PBA03299156	20881002-c751551c-d9bc212e	KIT4033420857KN	\N	1	\N	\N	\N	2026-07-09 13:08:04.775389+00	2026-07-09 13:08:04.775395+00	\N
1129	1	4PBA03264712	4010840f-84c0501c-d9acc59d	KIT403330596HF9	\N	1	\N	\N	\N	2026-07-09 13:08:04.778855+00	2026-07-09 13:08:04.778862+00	\N
1130	1	4PBA03299130	20400205-46c0081c-d8ae1b53	KIT403342093DXH	\N	1	\N	\N	\N	2026-07-09 13:08:04.782321+00	2026-07-09 13:08:04.782328+00	\N
1131	1	4PBA03286939	20800f8e-45b2291c-598c23c9	KIT403330430SZ6	\N	1	\N	\N	\N	2026-07-09 13:08:04.785767+00	2026-07-09 13:08:04.785773+00	\N
1132	1	4PBA03298778	10b0151c-48e2541c-d938711b	KIT403341721CGN	\N	1	\N	\N	\N	2026-07-09 13:08:04.78927+00	2026-07-09 13:08:04.789276+00	\N
1133	1	4PBA03286981	20700f08-45b2291c-590c8b67	KIT403330435KWS	\N	1	\N	\N	\N	2026-07-09 13:08:04.792673+00	2026-07-09 13:08:04.792679+00	\N
1134	1	4PBA03293928	20888a05-c751551c-d93c90c9	KIT403337141KNV	\N	1	\N	\N	\N	2026-07-09 13:08:04.796091+00	2026-07-09 13:08:04.796097+00	\N
1135	1	4PBA03262753	1010089c-84c0501c-d92cf64e	KIT403330647M66	\N	1	\N	\N	\N	2026-07-09 13:08:04.799595+00	2026-07-09 13:08:04.799602+00	\N
1136	1	4PBA03299154	50600001-00c2151c-1823abe3	KIT403342084S4K	\N	1	\N	\N	\N	2026-07-09 13:08:04.802989+00	2026-07-09 13:08:04.802995+00	\N
1137	1	4PBA03298754	509801a0-c751551c-d9b8f0ec	KIT403341713CSR	\N	1	\N	\N	\N	2026-07-09 13:08:04.806469+00	2026-07-09 13:08:04.806475+00	\N
1138	1	4PBA03263351	5078820f-84c0501c-d9ac561e	KIT403330654QCN	\N	1	\N	\N	\N	2026-07-09 13:08:04.809926+00	2026-07-09 13:08:04.809932+00	\N
1139	1	4PBA03299151	50b08b1b-48e2541c-d9348be3	KIT4033420779NS	\N	1	\N	\N	\N	2026-07-09 13:08:04.81334+00	2026-07-09 13:08:04.813346+00	\N
1140	1	4PBA03218949	2098050e-03220e1c-1837391c	KIT403264806TK4	\N	1	\N	\N	\N	2026-07-09 13:08:04.816832+00	2026-07-09 13:08:04.816838+00	\N
1141	1	4PBA03286927	30c8931a-4992211c-59a4a283	KIT403330415Z6D	\N	1	\N	\N	\N	2026-07-09 13:08:04.820273+00	2026-07-09 13:08:04.820279+00	\N
1142	1	4PBA03264577	20880f98-c751551c-d9bca1dc	KIT40333061296Z	\N	1	\N	\N	\N	2026-07-09 13:08:04.823863+00	2026-07-09 13:08:04.823869+00	\N
1143	1	4PBA03293896	30181088-84c0501c-d92c925f	KIT403337165PZR	\N	1	\N	\N	\N	2026-07-09 13:08:04.827389+00	2026-07-09 13:08:04.827395+00	\N
1144	1	4PBA03264613	50108d88-84c0501c-d9acb4a6	KIT403330601CSC	\N	1	\N	\N	\N	2026-07-09 13:08:04.830866+00	2026-07-09 13:08:04.830872+00	\N
1145	1	4PBA03264786	20108a0b-84c0501c-d92ce5da	KIT403330616BTX	\N	1	\N	\N	\N	2026-07-09 13:08:04.834384+00	2026-07-09 13:08:04.83439+00	\N
1146	1	4PBA03286919	50708d96-45b2291c-598c1988	KIT403330416JBH	\N	1	\N	\N	\N	2026-07-09 13:08:04.837789+00	2026-07-09 13:08:04.837796+00	\N
1147	1	4PBA03277457	30c8028e-45b2291c-18ff2282	KIT40333067692K	\N	1	\N	\N	\N	2026-07-09 13:08:04.841221+00	2026-07-09 13:08:04.841227+00	\N
1148	1	4PBA03264685	50280c17-49e2541c-99dc3b7f	KIT403330574DCK	\N	1	\N	\N	\N	2026-07-09 13:08:04.844715+00	2026-07-09 13:08:04.844721+00	\N
1149	1	4PBA03299160	50400b02-45e22c1c-59b8f01c	KIT4033420754TV	\N	1	\N	\N	\N	2026-07-09 13:08:04.848135+00	2026-07-09 13:08:04.848141+00	\N
1150	1	4PBA03299157	00908b9a-03c01c1c-18db8a58	KIT403342074HRR	\N	1	\N	\N	\N	2026-07-09 13:08:04.851622+00	2026-07-09 13:08:04.851628+00	\N
1151	1	4PBA03286978	00c01813-c751551c-d930d5e6	KIT403330428VV6	\N	1	\N	\N	\N	2026-07-09 13:08:04.855033+00	2026-07-09 13:08:04.855039+00	\N
1152	1	4PBA03272597	20481a04-4992211c-59a8d25c	KIT4033306824HK	\N	1	\N	\N	\N	2026-07-09 13:08:04.858514+00	2026-07-09 13:08:04.85852+00	\N
1153	1	4PBA03284975	20b80483-c751551c-d9302921	KIT403330638JVG	\N	1	\N	\N	\N	2026-07-09 13:08:04.862004+00	2026-07-09 13:08:04.86201+00	\N
1154	1	4PBA03293876	3068058f-c751551c-d9c094ae	KIT40333717499Q	\N	1	\N	\N	\N	2026-07-09 13:08:04.865499+00	2026-07-09 13:08:04.865505+00	\N
1155	1	4PBA03262749	40780891-00c2151c-181f491d	KIT403330652FWF	\N	1	\N	\N	\N	2026-07-09 13:08:04.868892+00	2026-07-09 13:08:04.868898+00	\N
1156	1	4PBA03263701	40788f0a-c840511c-99cc410f	KIT403330594ZNX	\N	1	\N	\N	\N	2026-07-09 13:08:04.872275+00	2026-07-09 13:08:04.872281+00	\N
1157	1	4PBA03218670	10b8068a-01e16d1b-5846ca8e	KIT403264600SPW	\N	1	\N	\N	\N	2026-07-09 13:08:04.875674+00	2026-07-09 13:08:04.87568+00	\N
1158	1	4PBA03218951	00608d83-49e2541c-995465ba	KIT403264803TKM	\N	1	\N	\N	\N	2026-07-09 13:08:04.879031+00	2026-07-09 13:08:04.879037+00	\N
1159	1	4PBA03264765	30881019-c751551c-d9bcc1a5	KIT4033305752PG	\N	1	\N	\N	\N	2026-07-09 13:08:04.882503+00	2026-07-09 13:08:04.88251+00	\N
1160	1	4PBA03299087	20688a9d-c751551c-d9c05371	KIT403342064H2R	\N	1	\N	\N	\N	2026-07-09 13:08:04.885954+00	2026-07-09 13:08:04.885961+00	\N
1161	1	4PBA03264592	3088949a-c751551c-d9b88bce	KIT403330613PFG	\N	1	\N	\N	\N	2026-07-09 13:08:04.889425+00	2026-07-09 13:08:04.889431+00	\N
1162	1	4PBA03277483	10b09084-48e2541c-d934db92	KIT403330678XMR	\N	1	\N	\N	\N	2026-07-09 13:08:04.892807+00	2026-07-09 13:08:04.892813+00	\N
1163	1	4PBA03264548	4078060a-84c0501c-d92c771b	KIT4033306069TH	\N	1	\N	\N	\N	2026-07-09 13:08:04.896221+00	2026-07-09 13:08:04.896227+00	\N
1164	1	4PBA03299084	1030901b-01c2151c-18537a86	KIT403342068D98	\N	1	\N	\N	\N	2026-07-09 13:08:04.899683+00	2026-07-09 13:08:04.899689+00	\N
1165	1	4PBA03218930	20881a13-05e1311c-59648763	KIT403264812ZT7	\N	1	\N	\N	\N	2026-07-09 13:08:04.903109+00	2026-07-09 13:08:04.903115+00	\N
1166	1	4PBA03263659	4078910a-c840511c-99ccd150	KIT403330659GD9	\N	1	\N	\N	\N	2026-07-09 13:08:04.906601+00	2026-07-09 13:08:04.906608+00	\N
1167	1	4PBA03293933	20689389-c751551c-d9c0b334	KIT403337148NSQ	\N	1	\N	\N	\N	2026-07-09 13:08:04.910111+00	2026-07-09 13:08:04.910117+00	\N
1168	1	4PBA03264610	1088089a-c751551c-d93cf154	KIT403330610P4K	\N	1	\N	\N	\N	2026-07-09 13:08:04.913552+00	2026-07-09 13:08:04.913559+00	\N
1169	1	4PBA03218952	20608a82-49e2541c-99d4350e	KIT403264802MRT	\N	1	\N	\N	\N	2026-07-09 13:08:04.917044+00	2026-07-09 13:08:04.917051+00	\N
1170	1	4PBA03287000	10709296-45e22c1c-592cf300	KIT403330427ZZD	\N	1	\N	\N	\N	2026-07-09 13:08:04.920555+00	2026-07-09 13:08:04.920561+00	\N
1171	1	4PBA03299131	30b0041a-48e2541c-d9b85071	KIT403342087DK6	\N	1	\N	\N	\N	2026-07-09 13:08:04.923944+00	2026-07-09 13:08:04.92395+00	\N
1172	1	4PBA03293894	30901c85-03c01c1c-18df91e1	KIT40333717025T	\N	1	\N	\N	\N	2026-07-09 13:08:04.927372+00	2026-07-09 13:08:04.927378+00	\N
1173	1	4PBA03298759	00300c85-c7e13c1c-991c4597	KIT403341704MNB	\N	1	\N	\N	\N	2026-07-09 13:08:04.930872+00	2026-07-09 13:08:04.930878+00	\N
1174	1	4PBA03293935	00a08b84-c751551c-d934c865	KIT403337145TDT	\N	1	\N	\N	\N	2026-07-09 13:08:04.934379+00	2026-07-09 13:08:04.934385+00	\N
1175	1	4PBA03299152	10b0841b-48e2541c-d9387018	KIT4033420927RQ	\N	1	\N	\N	\N	2026-07-09 13:08:04.937889+00	2026-07-09 13:08:04.937895+00	\N
1176	1	4PBA03263785	1090838d-07a1281c-59188a57	KIT4033305997J7	\N	1	\N	\N	\N	2026-07-09 13:08:04.949082+00	2026-07-09 13:08:04.949088+00	\N
1177	1	4PBA03263663	40780712-84c0501c-d9ac0795	KIT403330655JCN	\N	1	\N	\N	\N	2026-07-09 13:08:04.952548+00	2026-07-09 13:08:04.952554+00	\N
1178	1	4PBA03286915	00a88ea0-48e2541c-d9b8637b	KIT403330407QB4	\N	1	\N	\N	\N	2026-07-09 13:08:04.955934+00	2026-07-09 13:08:04.955941+00	\N
1179	1	4PBA03298727	30809599-07a1281c-599ca620	KIT403341712226	\N	1	\N	\N	\N	2026-07-09 13:08:04.959341+00	2026-07-09 13:08:04.959347+00	\N
1180	1	4PBA03286909	00209811-01c2151c-18d7851b	KIT403330424DDK	\N	1	\N	\N	\N	2026-07-09 13:08:04.962753+00	2026-07-09 13:08:04.962759+00	\N
1181	1	4PBA03263691	4078200e-84c0501c-d9acb82e	KIT40333066354Q	\N	1	\N	\N	\N	2026-07-09 13:08:04.966094+00	2026-07-09 13:08:04.9661+00	\N
1182	1	4PBA03218932	00888e12-05e1311c-59e4b4e2	KIT403264811JPS	\N	1	\N	\N	\N	2026-07-09 13:08:04.969483+00	2026-07-09 13:08:04.969489+00	\N
1183	1	4PBA03293913	40b0208c-46c0081c-d8322175	KIT403337147KFM	\N	1	\N	\N	\N	2026-07-09 13:08:04.972981+00	2026-07-09 13:08:04.972988+00	\N
1184	1	4PBA03293905	30608720-07a1281c-598c6bef	KIT403337189KXB	\N	1	\N	\N	\N	2026-07-09 13:08:04.976376+00	2026-07-09 13:08:04.976383+00	\N
1185	1	4PBA03287074	00a00a85-45e22c1c-59a466bd	KIT4033305868X6	\N	1	\N	\N	\N	2026-07-09 13:08:04.979827+00	2026-07-09 13:08:04.979833+00	\N
1186	1	4PBA03299148	5020820a-c7e13c1c-992080ed	KIT403342089Q7V	\N	1	\N	\N	\N	2026-07-09 13:08:04.983267+00	2026-07-09 13:08:04.983273+00	\N
1187	1	4PBA03297830	00a00085-c751551c-d9b4588d	KIT403340914NGK	\N	1	\N	\N	\N	2026-07-09 13:08:04.986664+00	2026-07-09 13:08:04.98667+00	\N
1188	1	4PBA03297942	00908b17-03c01c1c-185b4a7f	KIT40334092356Z	\N	1	\N	\N	\N	2026-07-09 13:08:04.990243+00	2026-07-09 13:08:04.990249+00	\N
1189	1	4PBA03297860	20a08985-c751551c-d9b43808	KIT4033409529N2	\N	1	\N	\N	\N	2026-07-09 13:08:04.993749+00	2026-07-09 13:08:04.993756+00	\N
1190	1	4PBA03297892	20888706-c751551c-d9bc60e1	KIT403340949BCV	\N	1	\N	\N	\N	2026-07-09 13:08:04.997235+00	2026-07-09 13:08:04.997242+00	\N
1191	1	4PBA03297839	30681d88-c751551c-d9c01557	KIT4033409177PB	\N	1	\N	\N	\N	2026-07-09 13:08:05.000785+00	2026-07-09 13:08:05.000791+00	\N
1192	1	4PBA03297941	40901515-03c01c1c-185fe126	KIT4033409197JX	\N	1	\N	\N	\N	2026-07-09 13:08:05.004307+00	2026-07-09 13:08:05.004314+00	\N
1193	1	4PBA03297934	50b08221-48e2541c-d9b40b16	KIT403340930BFP	\N	1	\N	\N	\N	2026-07-09 13:08:05.007803+00	2026-07-09 13:08:05.007809+00	\N
1194	1	4PBA03297924	50901915-03c01c1c-185fe126	KIT4033409448RM	\N	1	\N	\N	\N	2026-07-09 13:08:05.011272+00	2026-07-09 13:08:05.011278+00	\N
1195	1	4PBA03297766	10b02105-48e2541c-d9b8711a	KIT4033408254VB	\N	1	\N	\N	\N	2026-07-09 13:08:05.014833+00	2026-07-09 13:08:05.014841+00	\N
1196	1	4PBA03297927	30a09f08-c751551c-d9b417d1	KIT403340936224	\N	1	\N	\N	\N	2026-07-09 13:08:05.018541+00	2026-07-09 13:08:05.018549+00	\N
1197	1	4PBA03297935	00380a1e-c7e13c1c-991ce121	KIT403340921KCR	\N	1	\N	\N	\N	2026-07-09 13:08:05.022185+00	2026-07-09 13:08:05.022192+00	\N
1198	1	4PBA03218923	10b08383-48e2541c-d9382041	KIT403264810HZ4	\N	1	\N	\N	\N	2026-07-09 13:08:05.02576+00	2026-07-09 13:08:05.025769+00	\N
1199	1	4PBA03297828	00680b8b-c751551c-d9c04478	KIT403340918W8J	\N	1	\N	\N	\N	2026-07-09 13:08:05.029446+00	2026-07-09 13:08:05.029453+00	\N
1200	1	4PBA03297908	40b00621-48e2541c-d938d0be	KIT403340948KXM	\N	1	\N	\N	\N	2026-07-09 13:08:05.033178+00	2026-07-09 13:08:05.033188+00	\N
1201	1	4PBA03297914	20880507-c751551c-d93ca1a6	KIT403340943HGW	\N	1	\N	\N	\N	2026-07-09 13:08:05.036845+00	2026-07-09 13:08:05.036852+00	\N
1202	1	4PBA03297909	40b08621-48e2541c-d9b40b16	KIT403340925RJG	\N	1	\N	\N	\N	2026-07-09 13:08:05.246785+00	2026-07-09 13:08:05.246798+00	\N
1203	1	4PBA03297864	40b0911f-48e2541c-d9342b95	KIT403340916JGH	\N	1	\N	\N	\N	2026-07-09 13:08:05.251228+00	2026-07-09 13:08:05.251239+00	\N
1204	1	4PBA03297816	50888207-c751551c-d93c80d1	KIT403340946SXX	\N	1	\N	\N	\N	2026-07-09 13:08:05.255496+00	2026-07-09 13:08:05.255507+00	\N
1205	1	4PBA03297910	30b00522-48e2541c-d9b8b016	KIT40334095076F	\N	1	\N	\N	\N	2026-07-09 13:08:05.259537+00	2026-07-09 13:08:05.259547+00	\N
1206	1	4PBA03297919	50388c20-c7e13c1c-991c0096	KIT403340942SDQ	\N	1	\N	\N	\N	2026-07-09 13:08:05.263617+00	2026-07-09 13:08:05.263628+00	\N
1207	1	4PBA03297787	4018099f-49e2541c-99e41944	KIT40334091594R	\N	1	\N	\N	\N	2026-07-09 13:08:05.267632+00	2026-07-09 13:08:05.267642+00	\N
1208	1	4PBA03297795	40b08321-48e2541c-d938a0ed	KIT403340911B8C	\N	1	\N	\N	\N	2026-07-09 13:08:05.271661+00	2026-07-09 13:08:05.271671+00	\N
1209	1	4PBA03297826	40188fa0-49e2541c-99644812	KIT403340938RFC	\N	1	\N	\N	\N	2026-07-09 13:08:05.275636+00	2026-07-09 13:08:05.275646+00	\N
1210	1	4PBA03297865	40b08522-48e2541c-d9b42b8b	KIT403340910HHM	\N	1	\N	\N	\N	2026-07-09 13:08:05.279508+00	2026-07-09 13:08:05.279518+00	\N
1212	1	4PBA03297858	40680688-c751551c-d940d42a	KIT403340958SJ8	\N	1	\N	\N	\N	2026-07-09 13:08:05.287308+00	2026-07-09 13:08:05.287318+00	\N
1213	1	4PBA03297876	00388c22-c7e13c1c-991c107a	KIT403340947B8Z	\N	1	\N	\N	\N	2026-07-09 13:08:05.291165+00	2026-07-09 13:08:05.291175+00	\N
1215	1	4PBA03297870	50880c07-c751551c-d93c51cd	KIT4033409418RB	\N	1	\N	\N	\N	2026-07-09 13:08:05.299017+00	2026-07-09 13:08:05.299028+00	\N
1216	1	4PBA03297929	10888606-c751551c-d93ca03d	KIT403340924WD7	\N	1	\N	\N	\N	2026-07-09 13:08:05.303046+00	2026-07-09 13:08:05.303056+00	\N
1217	1	4PBA03297895	50a02282-c751551c-d9349add	KIT4033409267V5	\N	1	\N	\N	\N	2026-07-09 13:08:05.306975+00	2026-07-09 13:08:05.306985+00	\N
1218	1	4PBA03297921	2078108e-c751551c-d9bc19c9	KIT403340937DBD	\N	1	\N	\N	\N	2026-07-09 13:08:05.310951+00	2026-07-09 13:08:05.310961+00	\N
1219	1	4PBA03297948	00880b06-c751551c-d93c3120	KIT403340920Z5R	\N	1	\N	\N	\N	2026-07-09 13:08:05.314928+00	2026-07-09 13:08:05.314938+00	\N
1220	1	4PBA03297890	00888206-c751551c-d93ca03d	KIT4033409548QR	\N	1	\N	\N	\N	2026-07-09 13:08:05.318948+00	2026-07-09 13:08:05.318958+00	\N
578	1	4PBA03299371	30201b15-49e2541c-99602595	KIT403342281J8N	SL-DF-14298897-15697-32	1	\N	\N	\N	2026-07-09 13:07:59.943372+00	2026-07-15 12:01:21.109779+00	\N
761	1	4PBA03328634VBG	0020180c-45e22c1c-59bc7513	KIT403371711GVW	SL-DF-14319973-31883-16	1	\N	\N	\N	2026-07-09 13:08:01.15055+00	2026-07-15 12:01:21.708417+00	\N
126	1	4PBA03293335	30681d8e-c751551c-d9c0056b	KIT403336608MFT	SL-DF-7063261-31071-45	3	\N	\N	\N	2026-07-09 13:07:57.215484+00	2026-07-09 13:07:57.21549+00	\N
227	1	4PBA03294571	20188993-49e2541c-99e4281c	KIT403337807W4C	SL-DF-7208515-55459-64	3	\N	\N	\N	2026-07-09 13:07:57.818263+00	2026-07-09 13:07:57.818274+00	\N
288	1	4PBA03293267	5068178c-c751551c-d94045a9	KIT4033365902WQ	SL-DF-6567191-51018-58	3	\N	\N	\N	2026-07-09 13:07:58.04864+00	2026-07-09 13:07:58.04865+00	\N
224	1	4PBA03293221	50980ca0-c7e13c1c-999c98e5	KIT4033364789TQ	SL-DF-7641725-55856-69	3	\N	\N	\N	2026-07-09 13:07:57.806036+00	2026-07-09 13:07:57.806047+00	\N
528	1	4PBA03293105	50b88c9f-c751551c-d9b0475a	KIT403336410TCD	SL-DF-10261368-62908-8	3	\N	\N	\N	2026-07-09 13:07:59.746546+00	2026-07-09 13:07:59.746554+00	\N
412	1	4PBA03293040	00c08b1d-c751551c-d9b00309	KIT403336364BCB	SL-DF-10345403-97298-11	3	\N	\N	\N	2026-07-09 13:07:59.016583+00	2026-07-09 13:07:59.016593+00	\N
383	1	4PBA03293088	00a89a96-48e2541c-d938a373	KIT403336365GFN	SL-DF-10307331-53553-95	3	\N	\N	\N	2026-07-09 13:07:58.674227+00	2026-07-09 13:07:58.674233+00	\N
347	1	4PBA03293059	40909c05-03c01c1c-18dbe931	KIT4033363907PV	SL-DF-10307030-53112-82	3	\N	\N	\N	2026-07-09 13:07:58.541526+00	2026-07-09 13:07:58.541537+00	\N
402	1	4PBA03293054	00180105-4992211c-59b0312c	KIT403336393RQK	SL-DF-10756863-73569-22	3	\N	\N	\N	2026-07-09 13:07:58.969473+00	2026-07-09 13:07:58.969485+00	\N
496	1	4PBA03293069	10a81597-48e2541c-d938068e	KIT403336398W55	SL-DF-11026334-41509-95	3	\N	\N	\N	2026-07-09 13:07:59.365898+00	2026-07-09 13:07:59.365909+00	\N
332	1	4PBA03293119	30180497-49e2541c-9964b90e	KIT403336406775	SL-DF-10127263-53523-96	3	\N	\N	\N	2026-07-09 13:07:58.479076+00	2026-07-09 13:07:58.479086+00	\N
1245	1	4PBA01366571	20a0041c-48002a19-18c9e76e	KIT401437855JB7	SL-DF-11026508-17131-92	2	\N	\N	\N	2026-07-09 13:08:05.417927+00	2026-07-23 13:34:50.231373+00	\N
1244	1	M1HT0294812925F	111006a2-41725401-d9e52a94	KIT4M02841827B4F	SL-DF-9874296-39626-79	2	\N	\N	\N	2026-07-09 13:08:05.414421+00	2026-07-23 13:37:16.749863+00	\N
1243	1	M1HT02948138SWR	11101405-41725401-d9655bc7	KIT4M028418462JC	SL-DF-10397743-76205-10	2	\N	\N	\N	2026-07-09 13:08:05.410826+00	2026-07-23 13:46:30.585359+00	\N
1230	1	M1HT02948152HFK	21808724-43924000-d919e969	KIT4M02841831PFD	SL-DF-10397227-19175-10	2	\N	\N	\N	2026-07-09 13:08:05.358624+00	2026-07-09 13:08:05.358634+00	\N
1242	1	M1HT02948148B75	2178948e-43924000-d9992b66	KIT4M02841851CRW	SL-DF-9700099-98870-74	2	\N	\N	\N	2026-07-09 13:08:05.406882+00	2026-07-19 22:00:00+00	\N
1238	1	M1HT03105508N6X	11189b93-01906801-191ac6ee	KIT4M03011463FW4	\N	2	\N	\N	\N	2026-07-09 13:08:05.390676+00	2026-07-09 13:08:05.390686+00	\N
1228	1	4PBA02715074	30180290-45b2291c-59843936	KIT402775138MP6	SL-DF-7034186-55846-65	2	\N	\N	\N	2026-07-09 13:08:05.350609+00	2026-07-09 13:08:05.350619+00	\N
1229	1	4PBA02973889	50c81916-c900191c-186f61e5	KIT40302878896W	SL-DF-7034207-18178-56	2	\N	\N	\N	2026-07-09 13:08:05.354621+00	2026-07-09 13:08:05.354631+00	\N
1226	1	4PBA02417939	10109e84-0841411b-d8791993	KIT402491400NQS	SL-DF-7033387-80320-52	2	\N	\N	\N	2026-07-09 13:08:05.342758+00	2026-07-09 13:08:05.342769+00	\N
1227	1	4PBA02417932	20488a8d-c410851b-98ea3410	KIT402491401B4W	SL-DF-7034159-98925-70	2	\N	\N	\N	2026-07-09 13:08:05.346652+00	2026-07-09 13:08:05.346662+00	\N
1221	1	4PBA03297913	30088889-01c2151c-185b57aa	KIT403340953ZDK	\N	2	\N	\N	\N	2026-07-09 13:08:05.322893+00	2026-07-09 13:08:05.322903+00	\N
1222	1	4PBA01000092	01000000-00000000-00e42e99	KIT401069540	SL-5984845-14022-77	2	\N	\N	\N	2026-07-09 13:08:05.326849+00	2026-07-09 13:08:05.326859+00	\N
1225	1	4PBA02973869	00a89a95-88f1091c-d8665a6b	KIT4030287896C8	SL-DF-7033578-48620-61	2	\N	\N	\N	2026-07-09 13:08:05.338818+00	2026-07-09 13:08:05.338828+00	\N
1211	1	4PBA03297893	00a0818b-c751551c-d9b42810	KIT4033409554CP	\N	2	\N	\N	\N	2026-07-09 13:08:05.283381+00	2026-07-09 13:08:05.283391+00	\N
1214	1	4PBA03297888	00200a0d-49e2541c-99e02376	KIT403340951JK7	\N	2	\N	\N	\N	2026-07-09 13:08:05.295066+00	2026-07-09 13:08:05.295075+00	\N
500	1	4PBA03293078	50509893-c751551c-d9c4a215	KIT403336377P7P	SL-DF-9678763-40339-73	3	\N	\N	\N	2026-07-09 13:07:59.382871+00	2026-07-09 13:07:59.382882+00	\N
606	1	4PBA03293008	50a88196-48e2541c-d9b8d455	KIT4033363869RB	SL-DF-13625697-33272-12	3	\N	\N	\N	2026-07-09 13:08:00.267276+00	2026-07-09 13:08:00.267283+00	\N
297	1	4PBA03294513	00888e8f-c751551c-d9b89b78	KIT403337777ZCM	SL-DF-7127172-79011-53	3	\N	\N	\N	2026-07-09 13:07:58.084603+00	2026-07-09 13:07:58.084613+00	\N
527	1	4PBA03293052	00880d0d-45b2291c-59084bb3	KIT403336383RBZ	SL-DF-13626572-58457-17	3	\N	\N	\N	2026-07-09 13:07:59.742977+00	2026-07-09 13:07:59.742985+00	\N
812	1	4PBA03295696	00b00d81-48e2541c-d9b83042	KIT403338868KZ2	SL-DF-8984092-77542-73	3	\N	\N	\N	2026-07-09 13:08:02.034296+00	2026-07-09 13:08:02.034308+00	\N
442	1	4PBA03293066	10180706-4992211c-59b0e14a	KIT4033363875R6	SL-DF-13634193-45040-99	3	\N	\N	\N	2026-07-09 13:07:59.140572+00	2026-07-09 13:07:59.140583+00	\N
87	1	4PBA03293165	30688881-c751551c-d94054d4	KIT403336601VRS	SL-6115724-14129-68	3	\N	\N	\N	2026-07-09 13:07:56.840685+00	2026-07-09 13:07:56.840691+00	\N
314	1	4PBA03294583	50c88281-45b2291c-187ff224	KIT4033377976R4	SL-DF-6753566-12987-73	3	\N	\N	\N	2026-07-09 13:07:58.403738+00	2026-07-09 13:07:58.403748+00	\N
581	1	4PBA03293133	50508e92-c751551c-d9c4a283	KIT403336401FN4	SL-DF-11170514-45062-93	3	\N	\N	\N	2026-07-09 13:07:59.955439+00	2026-07-09 13:07:59.955449+00	\N
533	1	4PBA03293115	00188d06-4992211c-59b01000	KIT403336411NMZ	SL-DF-10759051-48535-9	3	\N	\N	\N	2026-07-09 13:07:59.764369+00	2026-07-09 13:07:59.764376+00	\N
20	1	4PBA01877997	3030108a-4310591b-589a4726	KIT4019594034N2	SL-5857532-64214-77	3	\N	\N	\N	2026-07-09 13:07:56.57104+00	2026-07-09 13:07:56.571051+00	\N
1240	1	M1HT03116845KTF	51b09702-44323800-99a5b641	KIT4M03011435V6Z	SL-DF-12074173-23378-4	3	\N	\N	\N	2026-07-09 13:08:05.398954+00	2026-07-09 13:08:05.398964+00	\N
49	1	4PBA03286941	50508b95-c751551c-d9c45334	KIT403330392GV7	SL-DF-7807547-60598-74	3	\N	\N	\N	2026-07-09 13:07:56.690629+00	2026-07-09 13:07:56.690639+00	\N
507	1	4PBA03293073	1038918b-45e22c1c-59b82324	KIT4033363829ST	SL-DF-13629721-57296-16	3	\N	\N	\N	2026-07-09 13:07:59.670951+00	2026-07-09 13:07:59.670958+00	\N
556	1	4PBA03293067	40a80997-48e2541c-d9b8652d	KIT403336374FHZ	SL-DF-13649706-59590-20	3	\N	\N	\N	2026-07-09 13:07:59.854276+00	2026-07-09 13:07:59.854285+00	\N
10	1	M1HT00597616	50900a81-8211211b-d82159ef	KIT4M00557695U92	SL-5199387-90751-89	3	\N	\N	\N	2026-07-09 13:07:56.532628+00	2026-07-09 13:07:56.532634+00	\N
247	1	4PBA03286942	30700296-45e22c1c-59acf408	KIT403330390ZFW	SL-DF-7502597-15580-62	3	\N	\N	\N	2026-07-09 13:07:57.893829+00	2026-07-09 13:07:57.893835+00	\N
481	1	4PBA03293130	00900003-03c01c1c-18db5b31	KIT403336405SQD	SL-DF-13631163-13782-1	3	\N	\N	\N	2026-07-09 13:07:59.30282+00	2026-07-09 13:07:59.302831+00	\N
19	1	4PBA01876771	0078001e-c0a0581b-1876cb6d	KIT401959408DJR	SL-4851250-12223-60	3	\N	\N	\N	2026-07-09 13:07:56.566963+00	2026-07-09 13:07:56.566979+00	\N
256	1	4PBA03293228	30188997-49e2541c-9964b8eb	KIT4033365924RR	SL-DF-6838276-32909-71	3	\N	\N	\N	2026-07-09 13:07:57.925766+00	2026-07-09 13:07:57.925774+00	\N
296	1	4PBA03294518	3038a106-45e22c1c-59b872b7	KIT403337772KMB	SL-6144014-34099-70	3	\N	\N	\N	2026-07-09 13:07:58.080641+00	2026-07-09 13:07:58.080651+00	\N
350	1	4PBA03293145	20c0021c-c751551c-d9b0645c	KIT403336396V8M	SL-DF-13625812-30184-0	3	\N	\N	\N	2026-07-09 13:07:58.554061+00	2026-07-09 13:07:58.554072+00	\N
344	1	4PBA03299327	20400305-45e22c1c-59b80075	KIT403342286B5J	SL-DF-13992291-54655-17	3	\N	\N	\N	2026-07-09 13:07:58.528939+00	2026-07-09 13:07:58.52895+00	\N
820	1	4PBA03295653	20989495-01e16d1b-584eb378	KIT403338892X8W	SL-DF-8984045-80939-75	3	\N	\N	\N	2026-07-09 13:08:02.14227+00	2026-07-09 13:08:02.142283+00	\N
450	1	4PBA03299357	30200512-49e2541c-996034b6	KIT403342285KWZ	SL-DF-14019190-94875-14	3	\N	\N	\N	2026-07-09 13:07:59.172567+00	2026-07-09 13:07:59.172577+00	\N
69	1	4PBA03293275	20188903-4992211c-593051a5	KIT403336589K69	SL-6147696-97144-89	3	\N	\N	\N	2026-07-09 13:07:56.771227+00	2026-07-09 13:07:56.771237+00	\N
543	1	4PBA03294669	50281784-45e22c1c-59bc11dd	KIT403337884QP5	SL-DF-14085847-98066-22	3	\N	\N	\N	2026-07-09 13:07:59.801629+00	2026-07-09 13:07:59.801639+00	\N
368	1	4PBA03293046	30a88a97-48e2541c-d9b8a448	KIT403336369BJN	SL-DF-11170532-74921-99	3	\N	\N	\N	2026-07-09 13:07:58.621028+00	2026-07-09 13:07:58.621034+00	\N
363	1	4PBA03286768	50701611-c751551c-d94051d5	KIT403330230QZT	SL-DF-12312149-77614-4	3	\N	\N	\N	2026-07-09 13:07:58.603295+00	2026-07-09 13:07:58.603301+00	\N
374	1	4PBA03293012	30c00f1c-c751551c-d93075da	KIT403336385H9P	SL-DF-12349669-39775-27	3	\N	\N	\N	2026-07-09 13:07:58.642171+00	2026-07-09 13:07:58.642177+00	\N
250	1	4PBA03293296	40188598-49e2541c-9964b887	KIT4033365635BW	SL-DF-7278358-44558-74	3	\N	\N	\N	2026-07-09 13:07:57.904491+00	2026-07-09 13:07:57.904499+00	\N
419	1	4PBA03293131	10908f04-03c01c1c-18db1a68	KIT403336403786	SL-DF-12884448-37241-12	3	\N	\N	\N	2026-07-09 13:07:59.044721+00	2026-07-09 13:07:59.044731+00	\N
217	1	4PBA03294569	00180192-49e2541c-99e4b86e	KIT403337804BST	SL-5840763-32863-80	3	\N	\N	\N	2026-07-09 13:07:57.777783+00	2026-07-09 13:07:57.777794+00	\N
134	1	4PBA03294431	0088998e-c751551c-d9382bce	KIT403337769P87	SL-5881821-51171-73	3	\N	\N	\N	2026-07-09 13:07:57.24279+00	2026-07-09 13:07:57.242796+00	\N
257	1	4PBA03293306	50180a98-49e2541c-996409a4	KIT4033365614XQ	SL-DF-8984523-92791-75	3	\N	\N	\N	2026-07-09 13:07:57.929412+00	2026-07-09 13:07:57.929419+00	\N
713	1	4PBA03295694	40b01481-48e2541c-d938e115	KIT403338886464	SL-DF-8983809-32707-72	3	\N	\N	\N	2026-07-09 13:08:00.956389+00	2026-07-09 13:08:00.956398+00	\N
113	1	4PBA03294511	50888190-c751551c-d93c6056	KIT403337791FF4	SL-5917161-75303-73	3	\N	\N	\N	2026-07-09 13:07:57.170639+00	2026-07-09 13:07:57.170647+00	\N
294	1	4PBA03294555	20188793-49e2541c-99e4a8da	KIT40333780955C	SL-5946580-28654-87	3	\N	\N	\N	2026-07-09 13:07:58.072735+00	2026-07-09 13:07:58.072746+00	\N
304	1	4PBA03294449	00180c93-49e2541c-9964d952	KIT4033377734PN	SL-5974345-64906-87	3	\N	\N	\N	2026-07-09 13:07:58.362007+00	2026-07-09 13:07:58.362018+00	\N
94	1	4PBA03294521	30181090-49e2541c-9964da14	KIT403337776GN5	SL-6095854-82437-86	3	\N	\N	\N	2026-07-09 13:07:56.864562+00	2026-07-09 13:07:56.864569+00	\N
222	1	4PBA03294458	20280384-45e22c1c-59bca0e7	KIT403337781XFR	SL-6099291-95261-84	3	\N	\N	\N	2026-07-09 13:07:57.797862+00	2026-07-09 13:07:57.797872+00	\N
267	1	4PBA03293297	20188806-4992211c-5930b12a	KIT403336575GZG	SL-6111014-34310-50	3	\N	\N	\N	2026-07-09 13:07:57.965427+00	2026-07-09 13:07:57.965434+00	\N
96	1	4PBA03294530	00c80c82-45b2291c-187f43a1	KIT403337764ZP8	SL-6113586-87150-76	3	\N	\N	\N	2026-07-09 13:07:56.871376+00	2026-07-09 13:07:56.871383+00	\N
226	1	4PBA03294537	00681695-c751551c-d940b57c	KIT40333776248S	SL-6132249-97533-79	3	\N	\N	\N	2026-07-09 13:07:57.814237+00	2026-07-09 13:07:57.814247+00	\N
162	1	4PBA03294385	10209c90-07a1281c-591c934e	KIT403337770TNG	SL-6159789-20740-83	3	\N	\N	\N	2026-07-09 13:07:57.338147+00	2026-07-09 13:07:57.338154+00	\N
253	1	4PBA03293285	50180b99-49e2541c-99646905	KIT4033365844S8	SL-6175008-57642-76	3	\N	\N	\N	2026-07-09 13:07:57.915214+00	2026-07-09 13:07:57.915222+00	\N
128	1	4PBA03294477	00608c85-00c2151c-18a38a16	KIT4033377749RX	SL-6204453-48786-82	3	\N	\N	\N	2026-07-09 13:07:57.222287+00	2026-07-09 13:07:57.222294+00	\N
84	1	4PBA03294177	50509895-c751551c-d9c49219	KIT403337384XZS	SL-6220301-32970-60	3	\N	\N	\N	2026-07-09 13:07:56.830484+00	2026-07-09 13:07:56.83049+00	\N
236	1	4PBA03294433	50189992-49e2541c-99e4c65e	KIT403337775NRS	SL-6223336-37342-69	3	\N	\N	\N	2026-07-09 13:07:57.854215+00	2026-07-09 13:07:57.854225+00	\N
161	1	4PBA03294528	00908c94-03c01c1c-185b3aba	KIT403337765X6Q	SL-6224786-34160-74	3	\N	\N	\N	2026-07-09 13:07:57.33469+00	2026-07-09 13:07:57.334697+00	\N
33	1	4PBA03293281	30380585-45e22c1c-59380521	KIT403336591V4X	SL-6223382-70525-70	3	\N	\N	\N	2026-07-09 13:07:56.62544+00	2026-07-09 13:07:56.625451+00	\N
251	1	4PBA03294556	00188b92-49e2541c-9964e8ad	KIT403337802S46	SL-6238824-71423-75	3	\N	\N	\N	2026-07-09 13:07:57.908071+00	2026-07-09 13:07:57.908088+00	\N
270	1	4PBA03294127	00880a0d-c751551c-d9bcc0ee	KIT4033373722KN	SL-6241120-97501-63	3	\N	\N	\N	2026-07-09 13:07:57.976227+00	2026-07-09 13:07:57.976235+00	\N
97	1	4PBA03293271	40188f96-49e2541c-996408be	KIT403336599H2R	SL-6241319-30892-73	3	\N	\N	\N	2026-07-09 13:07:56.874779+00	2026-07-09 13:07:56.874785+00	\N
50	1	4PBA03293273	20909503-03c01c1c-185b3a45	KIT403336595X2S	SL-6239194-20746-78	3	\N	\N	\N	2026-07-09 13:07:56.694701+00	2026-07-09 13:07:56.694712+00	\N
261	1	4PBA03293249	5068190d-00c2151c-18a3b7e4	KIT403336597BD2	SL-6258058-60464-79	3	\N	\N	\N	2026-07-09 13:07:57.943796+00	2026-07-09 13:07:57.943804+00	\N
130	1	4PBA03287063	00880116-45b2291c-59880a42	KIT403330543WT9	SL-6258006-72562-74	3	\N	\N	\N	2026-07-09 13:07:57.229147+00	2026-07-09 13:07:57.229154+00	\N
144	1	4PBA03293349	00708d93-45e22c1c-592c93b2	KIT403336605HMK	SL-6258321-33148-71	3	\N	\N	\N	2026-07-09 13:07:57.276697+00	2026-07-09 13:07:57.276703+00	\N
264	1	4PBA03293320	40509e89-c751551c-d944b2db	KIT403336604KX2	SL-6260195-30357-72	3	\N	\N	\N	2026-07-09 13:07:57.954571+00	2026-07-09 13:07:57.954579+00	\N
93	1	4PBA03293269	30680f8d-c751551c-d9404525	KIT403336598X95	SL-6260854-24944-79	3	\N	\N	\N	2026-07-09 13:07:56.86111+00	2026-07-09 13:07:56.861118+00	\N
110	1	4PBA03293299	20180504-4992211c-593082e5	KIT403336564T9F	SL-DF-7299006-26882-67	3	\N	\N	\N	2026-07-09 13:07:57.159964+00	2026-07-09 13:07:57.15997+00	\N
196	1	4PBA03294483	30689589-c751551c-d940437e	KIT4033377632SF	SL-6262873-59700-80	3	\N	\N	\N	2026-07-09 13:07:57.453808+00	2026-07-09 13:07:57.453815+00	\N
220	1	4PBA03294334	2020968e-07a1281c-599cd374	KIT403337792M28	SL-6323529-38035-74	3	\N	\N	\N	2026-07-09 13:07:57.789736+00	2026-07-09 13:07:57.789746+00	\N
127	1	4PBA03293265	50a88c97-48e2541c-d93814ea	KIT403336587WHN	SL-6323566-16048-75	3	\N	\N	\N	2026-07-09 13:07:57.218848+00	2026-07-09 13:07:57.218854+00	\N
51	1	4PBA03294578	50501697-c751551c-d9446518	KIT403337795ZPR	SL-6325778-37136-83	3	\N	\N	\N	2026-07-09 13:07:56.698691+00	2026-07-09 13:07:56.698701+00	\N
281	1	4PBA03294471	50888d8e-c751551c-d9b81b56	KIT403337790FSC	SL-6326585-44864-86	3	\N	\N	\N	2026-07-09 13:07:58.020797+00	2026-07-09 13:07:58.020807+00	\N
44	1	4PBA03294464	40901593-03c01c1c-185f311e	KIT403337793RXH	SL-6341672-38585-83	3	\N	\N	\N	2026-07-09 13:07:56.670284+00	2026-07-09 13:07:56.670295+00	\N
243	1	4PBA03294335	2020948e-07a1281c-599c23a3	KIT4033377896QD	SL-6341443-39043-69	3	\N	\N	\N	2026-07-09 13:07:57.879869+00	2026-07-09 13:07:57.879877+00	\N
210	1	4PBA03294494	20800e8d-45b2291c-598c6314	KIT403337785X2K	SL-6341690-17161-70	3	\N	\N	\N	2026-07-09 13:07:57.750149+00	2026-07-09 13:07:57.75016+00	\N
45	1	4PBA03293357	40180708-4992211c-59b0d152	KIT403336603QH4	SL-6260740-89226-77	3	\N	\N	\N	2026-07-09 13:07:56.674341+00	2026-07-09 13:07:56.674351+00	\N
229	1	4PBA03294492	2080941b-00c2151c-189fa244	KIT403337782QQ8	SL-6400097-84801-72	3	\N	\N	\N	2026-07-09 13:07:57.826312+00	2026-07-09 13:07:57.826323+00	\N
101	1	4PBA03293302	30b89497-c751551c-d9b06762	KIT403336562PCD	SL-DF-6499269-60840-71	3	\N	\N	\N	2026-07-09 13:07:56.888447+00	2026-07-09 13:07:56.888453+00	\N
39	1	4PBA03293279	3070870f-45e22c1c-59ac2450	KIT403336583HT4	SL-DF-6921958-55888-82	3	\N	\N	\N	2026-07-09 13:07:56.649776+00	2026-07-09 13:07:56.649787+00	\N
157	1	4PBA03293298	00189806-4992211c-5930e0c4	KIT403336560QCB	SL-DF-6568177-30633-63	3	\N	\N	\N	2026-07-09 13:07:57.320926+00	2026-07-09 13:07:57.320932+00	\N
105	1	4PBA03293276	00c001a3-45b2291c-18ff2664	KIT403336571G5G	SL-DF-6582286-96039-72	3	\N	\N	\N	2026-07-09 13:07:57.137648+00	2026-07-09 13:07:57.137654+00	\N
302	1	4PBA03293232	30c8048f-45b2291c-187f0309	KIT4033365594KJ	SL-DF-6583645-27472-67	3	\N	\N	\N	2026-07-09 13:07:58.345452+00	2026-07-09 13:07:58.345467+00	\N
109	1	4PBA03294561	10b01f04-48e2541c-d9b8f1ac	KIT403337805V96	SL-5627464-40971-80	3	\N	\N	\N	2026-07-09 13:07:57.156555+00	2026-07-09 13:07:57.156561+00	\N
293	1	4PBA03293216	20681b8e-c751551c-d9c0a561	KIT403336558W88	SL-DF-6619826-43540-62	3	\N	\N	\N	2026-07-09 13:07:58.068686+00	2026-07-09 13:07:58.068696+00	\N
81	1	4PBA03293286	50188d98-49e2541c-996427cb	KIT403336585ZRM	SL-DF-6635593-48822-69	3	\N	\N	\N	2026-07-09 13:07:56.819208+00	2026-07-09 13:07:56.819218+00	\N
245	1	4PBA03293294	50180097-49e2541c-99e44815	KIT403336580JPJ	SL-DF-6717200-20536-47	3	\N	\N	\N	2026-07-09 13:07:57.887007+00	2026-07-09 13:07:57.887013+00	\N
74	1	4PBA03287058	20b8109d-c7e13c1c-99985558	KIT40333054677T	SL-DF-6734901-43099-63	3	\N	\N	\N	2026-07-09 13:07:56.79118+00	2026-07-09 13:07:56.791191+00	\N
238	1	4PBA03294463	50901792-03c01c1c-185f01dc	KIT4033377717MR	SL-DF-6790783-53870-71	3	\N	\N	\N	2026-07-09 13:07:57.861866+00	2026-07-09 13:07:57.861875+00	\N
78	1	4PBA03294533	308810a0-0720721b-988e6885	KIT403337767C26	SL-DF-6768485-15532-68	3	\N	\N	\N	2026-07-09 13:07:56.807169+00	2026-07-09 13:07:56.807179+00	\N
301	1	4PBA03294167	30508896-c751551c-d9c44347	KIT403337383VNK	SL-DF-6839726-99441-76	3	\N	\N	\N	2026-07-09 13:07:58.100555+00	2026-07-09 13:07:58.100565+00	\N
92	1	4PBA03293272	00189898-49e2541c-99e4e6a6	KIT4033365939SM	SL-DF-6852356-28659-73	3	\N	\N	\N	2026-07-09 13:07:56.857721+00	2026-07-09 13:07:56.857728+00	\N
286	1	4PBA03294516	50509795-c751551c-d9c442bf	KIT403337780D87	SL-DF-6867367-80839-79	3	\N	\N	\N	2026-07-09 13:07:58.040701+00	2026-07-09 13:07:58.040712+00	\N
300	1	4PBA03294514	30500588-c751551c-d9c4440e	KIT403337786JV4	SL-DF-6891068-89947-83	3	\N	\N	\N	2026-07-09 13:07:58.096568+00	2026-07-09 13:07:58.096578+00	\N
859	1	4PBA03295723	40a09b13-c751551c-d9b4e718	KIT403338873F8T	SL-DF-8984341-68330-65	3	\N	\N	\N	2026-07-09 13:08:02.896354+00	2026-07-09 13:08:02.896366+00	\N
133	1	4PBA03293274	50908e03-03c01c1c-185b1a18	KIT403336588S4C	SL-DF-6942942-66449-73	3	\N	\N	\N	2026-07-09 13:07:57.239444+00	2026-07-09 13:07:57.23945+00	\N
120	1	4PBA03293282	50b80c9e-c751551c-d930a908	KIT403336594GZZ	SL-DF-6927632-74878-77	3	\N	\N	\N	2026-07-09 13:07:57.194838+00	2026-07-09 13:07:57.194845+00	\N
185	1	4PBA03293354	50188299-49e2541c-99647826	KIT4033366028SG	SL-DF-7016034-33899-61	3	\N	\N	\N	2026-07-09 13:07:57.416747+00	2026-07-09 13:07:57.416753+00	\N
240	1	4PBA03293277	00188205-4992211c-593021c4	KIT403336581G22	SL-DF-7036112-92148-52	3	\N	\N	\N	2026-07-09 13:07:57.868927+00	2026-07-09 13:07:57.868935+00	\N
29	1	4PBA03294519	00280b85-45e22c1c-59bca05b	KIT403337766XWK	SL-DF-7037062-26838-60	3	\N	\N	\N	2026-07-09 13:07:56.608177+00	2026-07-09 13:07:56.608189+00	\N
119	1	4PBA03294455	20909394-03c01c1c-18db7a80	KIT403337784BX9	SL-DF-7037014-14504-44	3	\N	\N	\N	2026-07-09 13:07:57.19139+00	2026-07-09 13:07:57.191396+00	\N
75	1	4PBA03294480	10288385-45e22c1c-59bc0085	KIT403337783JHW	SL-DF-7057780-20203-49	3	\N	\N	\N	2026-07-09 13:07:56.795139+00	2026-07-09 13:07:56.795149+00	\N
316	1	4PBA03293348	30700e90-45e22c1c-592c05b7	KIT403336609XG6	SL-DF-7060248-67450-57	3	\N	\N	\N	2026-07-09 13:07:58.41208+00	2026-07-09 13:07:58.41209+00	\N
1224	1	HPUNE90000013364	01000000-00000000-00c605d1	KITP00447676	SL-DF-7078657-46698-81	3	\N	\N	\N	2026-07-09 13:08:05.334861+00	2026-07-09 13:08:05.334872+00	\N
123	1	4PBA03294467	00689789-c751551c-d94003a8	KIT403337778TQJ	SL-DF-7178637-49105-66	3	\N	\N	\N	2026-07-09 13:07:57.205149+00	2026-07-09 13:07:57.205155+00	\N
200	1	4PBA03293303	409890a0-c7e13c1c-991c17ab	KIT403336566TMM	SL-DF-7212987-26036-61	3	\N	\N	\N	2026-07-09 13:07:57.467176+00	2026-07-09 13:07:57.467182+00	\N
1223	1	HPUNE90000013771	01000000-00000000-00c6527b	KITP00447675	SL-DF-7278370-33697-70	3	\N	\N	\N	2026-07-09 13:08:05.33081+00	2026-07-09 13:08:05.33082+00	\N
42	1	4PBA03293301	00a00004-c751551c-d9b478e9	KIT40333657392H	SL-DF-7298711-18049-65	3	\N	\N	\N	2026-07-09 13:07:56.662178+00	2026-07-09 13:07:56.662188+00	\N
198	1	4PBA03293307	30180299-49e2541c-9964091c	KIT4033365695JC	SL-DF-7304399-60360-58	3	\N	\N	\N	2026-07-09 13:07:57.460504+00	2026-07-09 13:07:57.460511+00	\N
32	1	4PBA03293287	50189797-49e2541c-9964e780	KIT403336567J84	SL-DF-7322065-31292-50	3	\N	\N	\N	2026-07-09 13:07:56.621334+00	2026-07-09 13:07:56.621349+00	\N
175	1	4PBA03286921	40b0070a-48e2541c-d938a03b	KIT403330389B7V	SL-DF-7465226-77176-68	3	\N	\N	\N	2026-07-09 13:07:57.382671+00	2026-07-09 13:07:57.382678+00	\N
188	1	4PBA03286952	10c08414-c751551c-d93084b1	KIT403330385H62	SL-DF-7468696-75771-81	3	\N	\N	\N	2026-07-09 13:07:57.426998+00	2026-07-09 13:07:57.427004+00	\N
184	1	4PBA03286928	10c8138e-4992211c-59a4d484	KIT403330399FFQ	SL-DF-7505936-60054-58	3	\N	\N	\N	2026-07-09 13:07:57.413303+00	2026-07-09 13:07:57.413309+00	\N
178	1	4PBA03293300	20a00416-c751551c-d934095f	KIT4033365682VV	SL-DF-7713762-37496-70	3	\N	\N	\N	2026-07-09 13:07:57.392895+00	2026-07-09 13:07:57.392901+00	\N
108	1	4PBA03293295	40180798-49e2541c-99646989	KIT403336572Z6G	SL-DF-7740133-85035-54	3	\N	\N	\N	2026-07-09 13:07:57.153153+00	2026-07-09 13:07:57.153159+00	\N
237	1	4PBA03286944	50708d99-45e22c1c-592cc3b2	KIT403330386Q7C	SL-DF-7971102-43546-57	3	\N	\N	\N	2026-07-09 13:07:57.858196+00	2026-07-09 13:07:57.858206+00	\N
275	1	4PBA03286943	50709997-45e22c1c-59ac92ae	KIT403330388FFJ	SL-DF-8000892-59361-59	3	\N	\N	\N	2026-07-09 13:07:57.996383+00	2026-07-09 13:07:57.996393+00	\N
57	1	4PBA03286932	5008178b-01c2151c-18db18c0	KIT403330403VX6	SL-DF-8294023-25615-55	3	\N	\N	\N	2026-07-09 13:07:56.722884+00	2026-07-09 13:07:56.722894+00	\N
9	1	M1HT00597604	30b00f8d-8211211b-d81d0415	KIT4M005576896MU	SL-6206476-65708-82	3	\N	\N	\N	2026-07-09 13:07:56.529151+00	2026-07-09 13:07:56.529157+00	\N
24	1	4PBA03293305	2098119f-c7e13c1c-999c19b8	KIT403336570FND	SL-DF-7339824-73665-71	3	\N	\N	\N	2026-07-09 13:07:56.587296+00	2026-07-09 13:07:56.587309+00	\N
265	1	4PBA03286947	10809116-00c2151c-181f328e	KIT403330393965	SL-DF-8561253-80043-53	3	\N	\N	\N	2026-07-09 13:07:57.958155+00	2026-07-09 13:07:57.958163+00	\N
651	1	4PBA03294691	00500c8a-4992211c-59a4692e	KIT403337923KQJ	SL-DF-8984133-65443-66	3	\N	\N	\N	2026-07-09 13:08:00.430617+00	2026-07-09 13:08:00.430627+00	\N
280	1	4PBA03286946	20a00584-45e22c1c-5924a7b1	KIT4033303878S7	SL-DF-8978796-70233-77	3	\N	\N	\N	2026-07-09 13:07:58.016795+00	2026-07-09 13:07:58.016806+00	\N
917	1	4PBA03295726	50b08100-48e2541c-d9b4bb02	KIT4033388724V6	SL-DF-9140876-22914-61	3	\N	\N	\N	2026-07-09 13:08:03.554304+00	2026-07-09 13:08:03.554311+00	\N
667	1	4PBA03295704	00909897-45e22c1c-592861aa	KIT4033388767JT	SL-DF-9191262-66009-59	3	\N	\N	\N	2026-07-09 13:08:00.494709+00	2026-07-09 13:08:00.494719+00	\N
856	1	4PBA03295712	50b09702-48e2541c-d9b43ad3	KIT403338878RT9	SL-DF-9243914-27445-62	3	\N	\N	\N	2026-07-09 13:08:02.842368+00	2026-07-09 13:08:02.842384+00	\N
731	1	4PBA03295714	00b09881-48e2541c-d9b44a9e	KIT403338869VWS	SL-DF-9423279-93871-72	3	\N	\N	\N	2026-07-09 13:08:01.028602+00	2026-07-09 13:08:01.028613+00	\N
544	1	4PBA03293074	2030109e-45e22c1c-59b86935	KIT403336384JZN	SL-DF-9429815-92327-69	3	\N	\N	\N	2026-07-09 13:07:59.805666+00	2026-07-09 13:07:59.805676+00	\N
434	1	4PBA03293072	0068810c-c751551c-d9c0332f	KIT40333636667C	SL-DF-9429649-46212-66	3	\N	\N	\N	2026-07-09 13:07:59.10697+00	2026-07-09 13:07:59.10698+00	\N
685	1	4PBA03295629	20289503-45e22c1c-59b80bdd	KIT403338900NZV	SL-DF-9429704-17941-65	3	\N	\N	\N	2026-07-09 13:08:00.567323+00	2026-07-09 13:08:00.567334+00	\N
693	1	4PBA03295686	20301b09-c7e13c1c-991c967f	KIT403338896JJZ	SL-DF-9429759-91077-77	3	\N	\N	\N	2026-07-09 13:08:00.59983+00	2026-07-09 13:08:00.599841+00	\N
361	1	4PBA03293092	40989d0e-45e22c1c-59242968	KIT403336361XJP	SL-DF-9489521-75949-80	3	\N	\N	\N	2026-07-09 13:07:58.596279+00	2026-07-09 13:07:58.596286+00	\N
684	1	4PBA03294658	40888490-c751551c-d93c9017	KIT40333789249B	SL-DF-9489677-80033-72	3	\N	\N	\N	2026-07-09 13:08:00.562999+00	2026-07-09 13:08:00.56301+00	\N
495	1	4PBA03293095	10381e8d-45e22c1c-59b805cb	KIT403336357HCZ	SL-DF-9509554-74467-73	3	\N	\N	\N	2026-07-09 13:07:59.361665+00	2026-07-09 13:07:59.361677+00	\N
142	1	4PBA03293139	10388384-45e22c1c-593884ab	KIT403336557M9Z	SL-DF-8881189-20988-78	3	\N	\N	\N	2026-07-09 13:07:57.269889+00	2026-07-09 13:07:57.269895+00	\N
469	1	4PBA03293123	30680f8c-c751551c-d94045a9	KIT403336402TXJ	SL-DF-9645038-16915-65	3	\N	\N	\N	2026-07-09 13:07:59.253201+00	2026-07-09 13:07:59.253212+00	\N
299	1	4PBA03293333	3068888e-c751551c-d940347c	KIT403336606KVD	SL-DF-6809013-14976-62	3	\N	\N	\N	2026-07-09 13:07:58.092508+00	2026-07-09 13:07:58.092518+00	\N
367	1	4PBA03293075	30388722-45e22c1c-59b854a4	KIT40333635667H	SL-DF-9773347-71307-66	3	\N	\N	\N	2026-07-09 13:07:58.617517+00	2026-07-09 13:07:58.617524+00	\N
359	1	4PBA03293106	10381e8b-45e22c1c-59b8f5d2	KIT4033363594V2	SL-DF-10023476-29780-5	3	\N	\N	\N	2026-07-09 13:07:58.589203+00	2026-07-09 13:07:58.589209+00	\N
355	1	4PBA03293094	50380c8f-45e22c1c-59b8545b	KIT403336358HVD	SL-DF-10439209-72065-4	3	\N	\N	\N	2026-07-09 13:07:58.574927+00	2026-07-09 13:07:58.574937+00	\N
506	1	4PBA03293089	40a88397-48e2541c-d938454c	KIT403336368G2Q	SL-DF-10522561-52716-99	3	\N	\N	\N	2026-07-09 13:07:59.667367+00	2026-07-09 13:07:59.667374+00	\N
441	1	4PBA03293086	50988102-45e22c1c-5924aa6a	KIT403336373ZC2	SL-DF-10525060-92366-1	3	\N	\N	\N	2026-07-09 13:07:59.134985+00	2026-07-09 13:07:59.134996+00	\N
614	1	4PBA03293064	00181805-4992211c-59b012e9	KIT403336388W6F	SL-DF-10500261-81484-96	3	\N	\N	\N	2026-07-09 13:08:00.295044+00	2026-07-09 13:08:00.29505+00	\N
482	1	4PBA03293071	40689b01-c751551c-d9c0b2b3	KIT403336362CFR	SL-DF-9700952-29044-59	3	\N	\N	\N	2026-07-09 13:07:59.306897+00	2026-07-09 13:07:59.306907+00	\N
102	1	4PBA03294510	3080938d-45b2291c-590c4278	KIT403337768GC8	SL-DF-7057725-82460-61	3	\N	\N	\N	2026-07-09 13:07:57.118974+00	2026-07-09 13:07:57.118985+00	\N
497	1	4PBA03293083	40188697-49e2541c-9964881e	KIT403336370XKK	SL-DF-10579504-80476-12	3	\N	\N	\N	2026-07-09 13:07:59.370081+00	2026-07-09 13:07:59.370091+00	\N
532	1	4PBA03293057	00500a92-c751551c-d9442446	KIT403336371DHH	SL-DF-10603194-61328-0	3	\N	\N	\N	2026-07-09 13:07:59.760774+00	2026-07-09 13:07:59.760782+00	\N
566	1	4PBA03293051	00908206-03c01c1c-18db9aa9	KIT403336389M9M	SL-DF-10754492-13223-99	3	\N	\N	\N	2026-07-09 13:07:59.89477+00	2026-07-09 13:07:59.894781+00	\N
557	1	4PBA03293036	20a81097-48e2541c-d938b62d	KIT4033363675MN	SL-DF-10781849-26385-18	3	\N	\N	\N	2026-07-09 13:07:59.858393+00	2026-07-09 13:07:59.858403+00	\N
480	1	4PBA03293077	10508492-c751551c-d9c46347	KIT403336378VBR	SL-DF-10784405-34804-4	3	\N	\N	\N	2026-07-09 13:07:59.298582+00	2026-07-09 13:07:59.298592+00	\N
508	1	4PBA03293122	5068008f-c751551c-d94024d8	KIT4033364097GM	SL-DF-11086585-97395-23	3	\N	\N	\N	2026-07-09 13:07:59.674487+00	2026-07-09 13:07:59.674493+00	\N
379	1	4PBA03293117	30181107-4992211c-59b06286	KIT403336404HQP	SL-DF-11244512-68581-4	3	\N	\N	\N	2026-07-09 13:07:58.659766+00	2026-07-09 13:07:58.659773+00	\N
418	1	4PBA03293101	50a81794-48e2541c-d9b8b54b	KIT403336412D7G	SL-DF-11274949-82814-16	3	\N	\N	\N	2026-07-09 13:07:59.040727+00	2026-07-09 13:07:59.040738+00	\N
13	1	4PBA01876761	10101f86-01e16d1b-58d25bc5	KIT401959409CK2	SL-4799321-33388-85	3	\N	\N	\N	2026-07-09 13:07:56.543618+00	2026-07-09 13:07:56.543625+00	\N
426	1	4PBA03293104	50b88d9e-c751551c-d9b0174a	KIT403336355295	SL-DF-11064295-89433-11	3	\N	\N	\N	2026-07-09 13:07:59.074829+00	2026-07-09 13:07:59.074839+00	\N
526	1	4PBA03293129	50a80b97-48e2541c-d938c5d2	KIT403336397F48	SL-DF-11891763-68767-26	3	\N	\N	\N	2026-07-09 13:07:59.739377+00	2026-07-09 13:07:59.739385+00	\N
479	1	4PBA03293060	00c89996-45e22c1c-591cb6ad	KIT403336392RHH	SL-DF-12127498-58335-14	3	\N	\N	\N	2026-07-09 13:07:59.294368+00	2026-07-09 13:07:59.294378+00	\N
827	1	4PBA03295695	40b08300-48e2541c-d93810c1	KIT403338888XD5	SL-DF-8985193-71425-70	3	\N	\N	\N	2026-07-09 13:08:02.294322+00	2026-07-09 13:08:02.294336+00	\N
872	1	4PBA03295722	10a09211-c751551c-d9b46786	KIT403338870JJJ	SL-DF-8984393-96217-77	3	\N	\N	\N	2026-07-09 13:08:03.12183+00	2026-07-09 13:08:03.121841+00	\N
255	1	4PBA03287065	2008118c-01c2151c-18db6896	KIT4033305392S7	SL-DF-8983973-46952-81	3	\N	\N	\N	2026-07-09 13:07:57.922286+00	2026-07-09 13:07:57.922293+00	\N
838	1	4PBA03294615	40a01f88-45e22c1c-59248874	KIT4033379026BR	SL-DF-8983930-47594-77	3	\N	\N	\N	2026-07-09 13:08:02.489984+00	2026-07-09 13:08:02.49+00	\N
866	1	4PBA03294639	50581600-03220e1c-184374ba	KIT403337905MNG	SL-DF-8983887-12494-79	3	\N	\N	\N	2026-07-09 13:08:03.054324+00	2026-07-09 13:08:03.054337+00	\N
715	1	4PBA03294606	00988c8d-c191891b-985a8889	KIT403337904CXX	SL-DF-8983855-60800-68	3	\N	\N	\N	2026-07-09 13:08:00.964296+00	2026-07-09 13:08:00.964306+00	\N
896	1	4PBA03294701	10680695-c751551c-d940a476	KIT403337920BW2	SL-DF-8983709-28062-70	3	\N	\N	\N	2026-07-09 13:08:03.245481+00	2026-07-09 13:08:03.245491+00	\N
894	1	4PBA03295673	00c80d16-4992211c-5924d402	KIT403338893JG2	SL-DF-8983669-89719-91	3	\N	\N	\N	2026-07-09 13:08:03.237693+00	2026-07-09 13:08:03.237702+00	\N
834	1	4PBA03295708	30a09510-c751551c-d9b4f7ea	KIT403338891DZ6	SL-DF-8983636-48007-70	3	\N	\N	\N	2026-07-09 13:08:02.422328+00	2026-07-09 13:08:02.422341+00	\N
690	1	4PBA03295643	10688583-c751551c-d9c0f39e	KIT403338864TQQ	SL-DF-8983603-44186-68	3	\N	\N	\N	2026-07-09 13:08:00.587724+00	2026-07-09 13:08:00.587735+00	\N
774	1	4PBA03294707	00908d92-03c01c1c-185b8a19	KIT403337922GK8	SL-DF-8983573-11440-61	3	\N	\N	\N	2026-07-09 13:08:01.203659+00	2026-07-09 13:08:01.203668+00	\N
700	1	4PBA03295720	3090881a-03c01c1c-18dbbb59	KIT403338867RBC	SL-DF-8983521-20820-56	3	\N	\N	\N	2026-07-09 13:08:00.628117+00	2026-07-09 13:08:00.628128+00	\N
691	1	4PBA03295678	10982189-c191891b-98daea39	KIT403338866ZT5	SL-DF-8983416-77979-86	3	\N	\N	\N	2026-07-09 13:08:00.591769+00	2026-07-09 13:08:00.591779+00	\N
852	1	4PBA03295717	30900207-0720721b-980e3323	KIT403338883GBD	SL-DF-8983272-71548-72	3	\N	\N	\N	2026-07-09 13:08:02.753042+00	2026-07-09 13:08:02.753054+00	\N
711	1	4PBA03294648	30b00302-48e2541c-d93880ef	KIT40333789942C	SL-DF-8983247-99136-77	3	\N	\N	\N	2026-07-09 13:08:00.948511+00	2026-07-09 13:08:00.948521+00	\N
263	1	4PBA03286934	20a00e84-45e22c1c-5924076b	KIT403330400QSV	SL-DF-8983207-92047-67	3	\N	\N	\N	2026-07-09 13:07:57.950954+00	2026-07-09 13:07:57.950962+00	\N
789	1	4PBA03294653	20908892-0720721b-980e53d4	KIT403337900BHQ	SL-DF-8983119-85983-80	3	\N	\N	\N	2026-07-09 13:08:01.406262+00	2026-07-09 13:08:01.406272+00	\N
1232	1	M1HT029481927NT	51881900-41725401-d9e52185	KIT4M02841850JGZ	SL-DF-13035086-49321-1	3	\N	\N	\N	2026-07-09 13:08:05.366603+00	2026-07-09 13:08:05.366613+00	\N
413	1	4PBA03293116	00908203-03c01c1c-18db8a05	KIT4033363997JM	SL-DF-13142146-34948-6	3	\N	\N	\N	2026-07-09 13:07:59.020708+00	2026-07-09 13:07:59.020719+00	\N
407	1	4PBA03293068	30a80497-48e2541c-d9b845cc	KIT4033363799WM	SL-DF-13306769-13986-18	3	\N	\N	\N	2026-07-09 13:07:58.996667+00	2026-07-09 13:07:58.996677+00	\N
575	1	4PBA03293109	50c89894-45e22c1c-591ce60d	KIT403336408XQG	SL-DF-13307690-43171-1	3	\N	\N	\N	2026-07-09 13:07:59.931206+00	2026-07-09 13:07:59.931216+00	\N
323	1	4PBA03293127	50a80d96-48e2541c-d9b865bd	KIT403336407Z6M	SL-DF-13309881-40409-6	3	\N	\N	\N	2026-07-09 13:07:58.441312+00	2026-07-09 13:07:58.441323+00	\N
551	1	4PBA03286765	10709b0d-87f1091c-189b800c	KIT40333022957Z	SL-DF-13458152-78215-8	3	\N	\N	\N	2026-07-09 13:07:59.834094+00	2026-07-09 13:07:59.834104+00	\N
1231	1	M1HT02948169SPJ	31100f8c-41725401-d9653b0a	KIT4M02841835WPT	\N	2	\N	\N	\N	2026-07-09 13:08:05.362635+00	2026-07-21 22:00:00+00	\N
1233	1	M1HT029481619PV	11102089-41725401-d9e52b9f	KIT4M02841828N8Q	\N	2	\N	\N	\N	2026-07-09 13:08:05.370659+00	2026-07-21 22:00:00+00	\N
1234	1	M1HT02948124RHQ	41109007-41725401-d9e589d9	KIT4M028418332XK	\N	2	\N	\N	\N	2026-07-09 13:08:05.374672+00	2026-07-21 22:00:00+00	\N
1235	1	M1HT02948095V9W	01101904-41725401-d9e5db94	KIT4M0284185424M	\N	2	\N	\N	\N	2026-07-09 13:08:05.378688+00	2026-07-21 22:00:00+00	\N
1236	1	M1HT03105692BR2	01a00c8d-87517c00-d9790b1a	KIT4M03011466BWX	\N	2	\N	\N	\N	2026-07-09 13:08:05.382654+00	2026-07-21 22:00:00+00	\N
1237	1	M1HT02948112T6G	21880584-41725401-d965e158	KIT4M0284183269W	\N	2	\N	\N	\N	2026-07-09 13:08:05.386714+00	2026-07-21 22:00:00+00	\N
1239	1	M1HT02948170BCF	21281d92-03e07c1c-99f9c8e9	KIT4M02841842VPS	SL-DF-9700079-98153-66	2	\N	\N	\N	2026-07-09 13:08:05.394844+00	2026-07-21 22:00:00+00	\N
1241	1	M1HT031057485QQ	11a0148d-87517c00-d9f9db76	KIT4M030114346WK	\N	2	\N	\N	\N	2026-07-09 13:08:05.402955+00	2026-07-21 22:00:00+00	\N
1246	1	M1HT01742712GNP	5068821f-01f0541c-d95cc662	KIT4M016504324Z2	SL-DF-11664111-79927-11	2	1	\N	2026-07-21	2026-07-09 13:08:05.421575+00	2026-08-26 14:07:33.222935+00	\N
34	1	4PBA03293264	30a88796-48e2541c-d93845d0	KIT4033365827KC	SL-6126609-17070-70	3	\N	\N	\N	2026-07-09 13:07:56.629453+00	2026-07-09 13:07:56.629463+00	\N
80	1	4PBA03293261	10388425-45e22c1c-5938e486	KIT4033366008JW	SL-6162130-47243-64	3	\N	\N	\N	2026-07-09 13:07:56.815249+00	2026-07-09 13:07:56.81526+00	\N
191	1	4PBA03293288	20509493-c751551c-d944535e	KIT403336578742	SL-6220391-65786-80	3	\N	\N	\N	2026-07-09 13:07:57.437041+00	2026-07-09 13:07:57.437047+00	\N
242	1	4PBA03293280	2038020b-45e22c1c-59b84479	KIT403336596NPW	SL-6128173-19282-75	3	\N	\N	\N	2026-07-09 13:07:57.876235+00	2026-07-09 13:07:57.876243+00	\N
\.


--
-- TOC entry 5189 (class 0 OID 72080)
-- Dependencies: 815
-- Data for Name: equipes; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.equipes (id, nom_equipe, target) FROM stdin;
\.


--
-- TOC entry 5113 (class 0 OID 69238)
-- Dependencies: 731
-- Data for Name: fiche_acceptation; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.fiche_acceptation (fiche_id, installation_id, id_collecte_odk, version_formulaire, date_collecte, debut_collecte, fin_collecte, appareil, latitude_collectee, longitude_collectee, altitude_m, precision_gps_m, statut, decision_acceptation, reserves, modifications_apporter, date_limite_correction, nom_representant_site, fonction_representant_site, nom_controleur, soumis_at, valide_at, created_at, updated_at) FROM stdin;
29	36	5bcd8d70-d220-43a7-ac28-1b707f43ce29	2026091506	2026-09-15	2026-09-15 09:58:24.01+00	2026-09-15 11:59:58.631+00	collect:r95AAMZfW2Y9V9kD	-3.157248	29.280205	815.40	4.85	soumise	acceptee	\N	Routeur starlink a mettre dans le bureau des resposables	\N	BIGIRINDAVYI AMEDEE	Chef de service sante	BIGIRINDAVYI AMEDEE	2026-09-15 10:00:16+00	\N	2026-11-03 19:12:22.571835+00	2026-11-03 19:12:22.571843+00
30	37	1ac33cf0-9e2b-47c7-80fb-b1a9b4fc4e46	2026091506	2026-09-23	2026-09-23 09:35:19.19+00	2026-09-23 17:54:23.463+00	collect:jLoIDjqEdWF8j26j	-3.144853	29.276473	841.80	2.90	soumise	avec_reserves	Chercher les couvertures de connecteurs et les gaines pour le câble starlink sur le toit .	\N	2026-09-30	Bigirindavyi Amédée	chef de service santé	Bigirindavyi Amédée	2026-09-23 15:54:28+00	\N	2026-11-03 19:12:37.156381+00	2026-11-03 19:12:37.156389+00
31	38	256d12fc-18e1-46cc-b6d7-8c43285bb257	2026091506	2026-09-15	2026-09-15 14:32:16.123+00	2026-09-15 21:54:01.468+00	collect:jLoIDjqEdWF8j26j	-2.980643	29.898827	1560.30	4.25	soumise	acceptee	\N	Regarder si les points d'accès d'Open clinic peuvent être adaptés au réseau mis en place.	\N	Arakaza Richard	Titulaire du CDS	Arakaza Richard	2026-09-15 19:54:09+00	\N	2026-11-03 19:12:52.019114+00	2026-11-03 19:12:52.019121+00
\.


--
-- TOC entry 5115 (class 0 OID 69254)
-- Dependencies: 733
-- Data for Name: fiche_installateur; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.fiche_installateur (fiche_installateur_id, fiche_id, installateur_id, nom_autre, entreprise_autre, est_principal, created_at) FROM stdin;
7	29	2	\N	\N	t	2026-11-03 19:12:37.12922+00
8	30	1	\N	\N	t	2026-11-03 19:12:52.013103+00
9	31	1	\N	\N	t	2026-11-03 19:13:07.320803+00
\.


--
-- TOC entry 5181 (class 0 OID 72026)
-- Dependencies: 807
-- Data for Name: fonctions; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.fonctions (id, nom) FROM stdin;
1	Technicien
2	Chauffeur
\.


--
-- TOC entry 5117 (class 0 OID 69261)
-- Dependencies: 735
-- Data for Name: fournisseur; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.fournisseur (id, raison_sociale, nom_commercial, personne_contact, fonction_contact, telephone, email, site_web, pays_id, ville, adresse, numero_rc, numero_nif, mode_paiement, devise_id, actif, created_at) FROM stdin;
1	Voluptatem duis volu	Ericsson Ishaka	Ratione sit minus do	Quibusdam dolores et	+25768685800	erickssonishaka@gmail.com	Placeat magna ipsam	7	BUJUMBURA	Burundi	Eiusmod magni sequi	Debitis maiores ulla	Recusandae Consequa	1	t	2026-07-09 15:04:40.734083+00
4	Fournisseur Test	MBX	TEST NYISHU	ADG	76202020	nyishu@gmail.com	Test	7	GITEGA	jabe	11	22	OK	2	t	2026-07-27 08:52:56.289812+00
5	ericsson Test	MBX	TEST NYISHU	ADG	76202020	eericsson048@gmail.com	Test	7	GITEGA	JABE	11	22	OK	1	t	2026-07-27 08:58:21.617522+00
\.


--
-- TOC entry 5119 (class 0 OID 69269)
-- Dependencies: 737
-- Data for Name: installateur; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.installateur (installateur_id, code_odk, nom_complet, entreprise, telephone, email, est_option_autre, actif, created_at, updated_at) FROM stdin;
1	iradukunda_beni_frey	IRADUKUNDA Béni-Frey	\N	\N	\N	f	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
2	irambona_brillant_divin	IRAMBONA Brillant Divin	\N	\N	\N	f	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
3	umuhuza_pierre_ardon	UMUHUZA Pierre Ardon	\N	\N	\N	f	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
4	nyandwi_lucas	NYANDWI Lucas	\N	\N	\N	f	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
5	nicayenzi_elvis	NICAYENZI Elvis	\N	\N	\N	f	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
6	autre	Autre (à préciser)	\N	\N	\N	t	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
\.


--
-- TOC entry 5121 (class 0 OID 69280)
-- Dependencies: 739
-- Data for Name: installation; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.installation (installation_id, site_reference_id, date_installation, numero_kit, numero_serie_antenne, numero_serie_routeur, numero_serie_qos, ssid_wifi, emplacement_community, longueur_ethernet_m, actif, created_at, updated_at) FROM stdin;
36	170	2026-09-15	KIT403371732WGV	02534212-504/B	W3WV000002809352	H1T0A8801569C	CDS_KAGWEMA_STARLINK	N/A	1.00	t	2026-11-03 19:12:22.569978+00	2026-11-03 19:12:22.569994+00
37	298	2026-09-23	KIT403371683V58	4PBA03328528X7K	W3WV000002920934	H1T0A88018911	ECOFO_KAGWEMA_STARLINK	N/A	25.00	t	2026-11-03 19:12:37.155499+00	2026-11-03 19:12:37.15551+00
38	230	2026-09-15	KIT403371743ZVN	4PBA03328691RMB	W3WV000002815700	H1RUB9M005543	Mugomera Starlink	A l'entrée du CDS	25.00	t	2026-11-03 19:12:52.018439+00	2026-11-03 19:12:52.018447+00
\.


--
-- TOC entry 5123 (class 0 OID 69295)
-- Dependencies: 741
-- Data for Name: installation_kit_starlink_json; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.installation_kit_starlink_json (id_json, data_json, traite, date_insertion) FROM stdin;
1	{\n      "_id": 820327995,\n      "formhub/uuid": "7886ad3c396d4257b2e5e65504365b1b",\n      "start": "2026-09-15T11:58:24.010+02:00",\n      "end": "2026-09-15T13:59:58.631+02:00",\n      "date_collecte": "2026-09-15",\n      "appareil": "collect:r95AAMZfW2Y9V9kD",\n      "id_collecte": "5bcd8d70-d220-43a7-ac28-1b707f43ce29",\n      "identification/province": "p_bubanza_982b3a",\n      "identification/district": "d_bubanza_bds_mpanda_f0cbbd",\n      "identification/commune": "c_bubanza_bds_mpanda_gihanga_5e6eac",\n      "identification/nom_site": "s_bubanza_bds_mpanda_gihanga_amahoro_de__29b65e",\n      "identification/nom_reference": "r_bi_169_mpanda_amahoro_de_kag_fosa2_7c8fa2",\n      "identification/coordonnees_gps": "-3.1572484 29.2802048 815.4 4.85",\n      "equipements/date_installation": "2026-09-15",\n      "equipements/numero_kit": "KIT403371732WGV",\n      "equipements/numero_serie_antenne": "02534212-504/B",\n      "equipements/numero_serie_routeur": "W3WV000002809352",\n      "equipements/numero_serie_qos": "H1T0A8801569C",\n      "equipements/ssid_wifi": "CDS_KAGWEMA_STARLINK",\n      "antenne/ant_batiment_pv": "na",\n      "antenne/ant_zone_degagee": "c",\n      "antenne/ant_fixation": "c",\n      "antenne/ant_ombre_pv": "nc",\n      "antenne/ant_ombre_pv_obs": "L'endroit o\\u00f9 il y'a  cabinet technique pas de prise \\u00e9lectrique pour brancher le routeur starlink ",\n      "antenne/ant_boulons": "c",\n      "antenne/ant_orientation": "c",\n      "antenne/ant_terre": "na",\n      "cables/cab_origine": "c",\n      "cables/cab_colliers_uv": "c",\n      "cables/cab_protection": "c",\n      "cables/cab_proprete": "c",\n      "cables/cab_goutte_eau": "c",\n      "cables/cab_etancheite": "c",\n      "routeur_starlink/rsl_local": "na",\n      "routeur_starlink/rsl_abri": "c",\n      "routeur_starlink/rsl_connexion": "c",\n      "routeur_starlink/rsl_alimentation": "na",\n      "routeur_qos/qos_emplacement": "c",\n      "routeur_qos/qos_modele": "c",\n      "routeur_qos/qos_abri": "c",\n      "routeur_qos/longueur_ethernet": "1.0",\n      "routeur_qos/qos_raccordement": "c",\n      "routeur_qos/qos_protection_cable": "c",\n      "routeur_qos/qos_proprete_cable": "c",\n      "routeur_qos/qos_goutte_eau": "c",\n      "routeur_qos/qos_etancheite": "na",\n      "community/emplacement_community": "N/A",\n      "community/community_securite": "na",\n      "community/community_alimentation": "na",\n      "fonctionnement/debit_descendant": "228.0",\n      "fonctionnement/debit_montant": "64.0",\n      "fonctionnement/latence": "36",\n      "fonctionnement/consommation_actuelle": "3",\n      "fonctionnement/quota_abonnement": "50",\n      "fonctionnement/suivi_photos": "c",\n      "fonctionnement/suivi_plateforme": "c",\n      "fonctionnement/suivi_pv": "c",\n      "fonctionnement/suivi_distance": "c",\n      "fonctionnement/suivi_formation": "c",\n      "fonctionnement/nb_personnes_formees": "2",\n      "preuves_photos/photos_generalites/photo_plaque_site": "1789468687187.jpg",\n      "preuves_photos/photos_generalites/photo_batiment_1": "1789468750083.jpg",\n      "preuves_photos/photos_generalites/photo_batiment_2": "1789468794642.jpg",\n      "preuves_photos/photos_antenne/photo_champ_pv": "1789468895396.jpg",\n      "preuves_photos/photos_antenne/photo_antenne_1": "1789468956318.jpg",\n      "preuves_photos/photos_antenne/photo_antenne_2": "1789468988574.jpg",\n      "preuves_photos/photos_antenne/photo_antenne_3": "1789469039538.jpg",\n      "preuves_photos/photos_antenne/photo_antenne_4": "1789469085844.jpg",\n      "preuves_photos/photos_antenne/photo_fixation_1": "1789469119505.jpg",\n      "preuves_photos/photos_antenne/photo_fixation_2": "1789469149232.jpg",\n      "preuves_photos/photos_antenne/photo_fixation_3": "1789469172683.jpg",\n      "preuves_photos/photos_antenne/photo_mise_terre": "1789469396536.jpg",\n      "preuves_photos/photos_antenne/photo_plaque_antenne": "1789469673254.jpg",\n      "preuves_photos/photos_cables/photo_cables_1": "1789469721899.jpg",\n      "preuves_photos/photos_cables/photo_cables_2": "1789469762925.jpg",\n      "preuves_photos/photos_cables/photo_traversee": "1789469792521.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_local_technique": "1789469810983.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_rsl_1": "1789469833091.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_rsl_2": "1789469859892.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_rsl_3": "1789469888707.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_plaque_rsl": "1789469972926.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_prise_rsl_1": "1789470017727.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_prise_rsl_2": "1789470048809.jpg",\n      "preuves_photos/photos_routeur_qos/photo_qos_emplacement": "1789470096329.jpg",\n      "preuves_photos/photos_routeur_qos/photo_qos_1": "1789470210445.jpg",\n      "preuves_photos/photos_routeur_qos/photo_qos_2": "1789470150792.jpg",\n      "preuves_photos/photos_routeur_qos/photo_qos_3": "1789470229653.jpg",\n      "preuves_photos/photos_routeur_qos/photo_plaque_qos": "1789470247982.jpg",\n      "preuves_photos/photos_routeur_qos/photo_eth_1": "1789470272829.jpg",\n      "preuves_photos/photos_routeur_qos/photo_eth_2": "1789470291268.jpg",\n      "preuves_photos/photos_routeur_qos/photo_eth_3": "1789470317369.jpg",\n      "preuves_photos/photos_routeur_qos/photo_eth_4": "1789470448563.jpg",\n      "preuves_photos/photos_routeur_qos/photo_prise_qos": "1789470467442.jpg",\n      "preuves_photos/photos_community/photo_comm_emplacement": "1789470494789.jpg",\n      "preuves_photos/photos_community/photo_comm_1": "1789470509224.jpg",\n      "preuves_photos/photos_community/photo_comm_2": "1789470521518.jpg",\n      "preuves_photos/photos_community/photo_comm_3": "1789470686734.jpg",\n      "preuves_photos/photos_community/photo_plaque_comm": "1789470727856.jpg",\n      "preuves_photos/photos_community/photo_prise_comm": "1789470816782.jpg",\n      "preuves_photos/photos_suivi/photo_wifi_1": "1789471119203.jpg",\n      "preuves_photos/photos_suivi/photo_wifi_2": "1789471140587.jpg",\n      "preuves_photos/photos_suivi/photo_formation_1": "1789473558844.jpg",\n      "preuves_photos/photos_suivi/photo_formation_2": "1789472904063.jpg",\n      "conclusion/nombre_non_conformites": "1",\n      "conclusion/modifications_apporter": "Routeur starlink a mettre dans le bureau des resposables",\n      "conclusion/decision_acceptation": "acceptee",\n      "conclusion/nom_representant_site": "BIGIRINDAVYI AMEDEE",\n      "conclusion/fonction_representant_site": "Chef de service sante",\n      "conclusion/signature_representant_site": "1789473465173.jpg",\n      "conclusion/installateur": "irambona_brillant_divin",\n      "conclusion/signature_installateur": "1789471244609.jpg",\n      "conclusion/nom_controleur": "BIGIRINDAVYI AMEDEE",\n      "conclusion/signature_controleur": "1789473492836.jpg",\n      "__version__": "vreQuTD9KQSfuxHb3GK8rd",\n      "meta/audit": "audit.csv",\n      "meta/instanceID": "uuid:ad876820-b37e-4d62-b9c9-e2f8d52d33ff",\n      "meta/instanceName": "r_bi_169_mpanda_amahoro_de_kag_fosa2_7c8fa2 - 2026-09-15",\n      "_xform_id_string": "aw4EnDhsdQoN9Jekj9Q7WV",\n      "_uuid": "ad876820-b37e-4d62-b9c9-e2f8d52d33ff",\n      "meta/rootUuid": "uuid:ad876820-b37e-4d62-b9c9-e2f8d52d33ff",\n      "_attachments": [\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att4iT4hxRkSm5Zby3h4ywLR/",\n          "mimetype": "text/comma-separated-values",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/audit.csv",\n          "media_file_basename": "audit.csv",\n          "uid": "att4iT4hxRkSm5Zby3h4ywLR",\n          "is_deleted": false,\n          "question_xpath": ""\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att4NavUBpdErcvxCPKQomdw/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789468750083.jpg",\n          "media_file_basename": "1789468750083.jpg",\n          "uid": "att4NavUBpdErcvxCPKQomdw",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att4NavUBpdErcvxCPKQomdw/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att4NavUBpdErcvxCPKQomdw/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att4NavUBpdErcvxCPKQomdw/small/",\n          "question_xpath": "preuves_photos/photos_generalites/photo_batiment_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atte9Jo5PKmP6RGTKFDTJRDr/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789468687187.jpg",\n          "media_file_basename": "1789468687187.jpg",\n          "uid": "atte9Jo5PKmP6RGTKFDTJRDr",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atte9Jo5PKmP6RGTKFDTJRDr/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atte9Jo5PKmP6RGTKFDTJRDr/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atte9Jo5PKmP6RGTKFDTJRDr/small/",\n          "question_xpath": "preuves_photos/photos_generalites/photo_plaque_site"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attEEBjpwdBtYpnPBpWyhUo4/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789468794642.jpg",\n          "media_file_basename": "1789468794642.jpg",\n          "uid": "attEEBjpwdBtYpnPBpWyhUo4",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attEEBjpwdBtYpnPBpWyhUo4/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attEEBjpwdBtYpnPBpWyhUo4/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attEEBjpwdBtYpnPBpWyhUo4/small/",\n          "question_xpath": "preuves_photos/photos_generalites/photo_batiment_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attCPGBGqMe8S7DG9iKRJePu/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789468895396.jpg",\n          "media_file_basename": "1789468895396.jpg",\n          "uid": "attCPGBGqMe8S7DG9iKRJePu",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attCPGBGqMe8S7DG9iKRJePu/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attCPGBGqMe8S7DG9iKRJePu/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attCPGBGqMe8S7DG9iKRJePu/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_champ_pv"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attx7bo5Bprutcoa4oFqb4qD/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789468956318.jpg",\n          "media_file_basename": "1789468956318.jpg",\n          "uid": "attx7bo5Bprutcoa4oFqb4qD",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attx7bo5Bprutcoa4oFqb4qD/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attx7bo5Bprutcoa4oFqb4qD/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attx7bo5Bprutcoa4oFqb4qD/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_antenne_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attVianGyQNezSUWNvEyKM2a/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789468988574.jpg",\n          "media_file_basename": "1789468988574.jpg",\n          "uid": "attVianGyQNezSUWNvEyKM2a",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attVianGyQNezSUWNvEyKM2a/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attVianGyQNezSUWNvEyKM2a/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attVianGyQNezSUWNvEyKM2a/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_antenne_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attjx9T9oZKsSmcA8yyfTssU/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789469039538.jpg",\n          "media_file_basename": "1789469039538.jpg",\n          "uid": "attjx9T9oZKsSmcA8yyfTssU",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attjx9T9oZKsSmcA8yyfTssU/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attjx9T9oZKsSmcA8yyfTssU/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attjx9T9oZKsSmcA8yyfTssU/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_antenne_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attU8HPXvAdTc6Wa4rqXVreK/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789469085844.jpg",\n          "media_file_basename": "1789469085844.jpg",\n          "uid": "attU8HPXvAdTc6Wa4rqXVreK",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attU8HPXvAdTc6Wa4rqXVreK/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attU8HPXvAdTc6Wa4rqXVreK/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attU8HPXvAdTc6Wa4rqXVreK/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_antenne_4"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attks2DLZtf5gchmXaiosvFV/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789469119505.jpg",\n          "media_file_basename": "1789469119505.jpg",\n          "uid": "attks2DLZtf5gchmXaiosvFV",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attks2DLZtf5gchmXaiosvFV/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attks2DLZtf5gchmXaiosvFV/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attks2DLZtf5gchmXaiosvFV/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_fixation_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attC9ytCrfRjmbbdELtoBuMh/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789469149232.jpg",\n          "media_file_basename": "1789469149232.jpg",\n          "uid": "attC9ytCrfRjmbbdELtoBuMh",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attC9ytCrfRjmbbdELtoBuMh/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attC9ytCrfRjmbbdELtoBuMh/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attC9ytCrfRjmbbdELtoBuMh/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_fixation_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att5JK5oK28x3kfsYYH5JPYm/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789469172683.jpg",\n          "media_file_basename": "1789469172683.jpg",\n          "uid": "att5JK5oK28x3kfsYYH5JPYm",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att5JK5oK28x3kfsYYH5JPYm/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att5JK5oK28x3kfsYYH5JPYm/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att5JK5oK28x3kfsYYH5JPYm/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_fixation_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attwaZMapUyXsibH8xVV4eDw/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789469396536.jpg",\n          "media_file_basename": "1789469396536.jpg",\n          "uid": "attwaZMapUyXsibH8xVV4eDw",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attwaZMapUyXsibH8xVV4eDw/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attwaZMapUyXsibH8xVV4eDw/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attwaZMapUyXsibH8xVV4eDw/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_mise_terre"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attLLRQDqLriVRU2nLiuGnYM/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789469673254.jpg",\n          "media_file_basename": "1789469673254.jpg",\n          "uid": "attLLRQDqLriVRU2nLiuGnYM",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attLLRQDqLriVRU2nLiuGnYM/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attLLRQDqLriVRU2nLiuGnYM/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attLLRQDqLriVRU2nLiuGnYM/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_plaque_antenne"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attAHvWKu5Gi9ZUsVxuuPKjD/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789469721899.jpg",\n          "media_file_basename": "1789469721899.jpg",\n          "uid": "attAHvWKu5Gi9ZUsVxuuPKjD",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attAHvWKu5Gi9ZUsVxuuPKjD/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attAHvWKu5Gi9ZUsVxuuPKjD/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attAHvWKu5Gi9ZUsVxuuPKjD/small/",\n          "question_xpath": "preuves_photos/photos_cables/photo_cables_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attRcmmJJG8N2g4ZSEgH2SY3/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789469762925.jpg",\n          "media_file_basename": "1789469762925.jpg",\n          "uid": "attRcmmJJG8N2g4ZSEgH2SY3",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attRcmmJJG8N2g4ZSEgH2SY3/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attRcmmJJG8N2g4ZSEgH2SY3/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attRcmmJJG8N2g4ZSEgH2SY3/small/",\n          "question_xpath": "preuves_photos/photos_cables/photo_cables_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atthB8h4asU8vZpZ9AtTMSr6/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789469792521.jpg",\n          "media_file_basename": "1789469792521.jpg",\n          "uid": "atthB8h4asU8vZpZ9AtTMSr6",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atthB8h4asU8vZpZ9AtTMSr6/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atthB8h4asU8vZpZ9AtTMSr6/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atthB8h4asU8vZpZ9AtTMSr6/small/",\n          "question_xpath": "preuves_photos/photos_cables/photo_traversee"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attQmi47PomUPiJXucwPHpYz/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789469810983.jpg",\n          "media_file_basename": "1789469810983.jpg",\n          "uid": "attQmi47PomUPiJXucwPHpYz",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attQmi47PomUPiJXucwPHpYz/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attQmi47PomUPiJXucwPHpYz/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attQmi47PomUPiJXucwPHpYz/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_local_technique"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attyvksfwtMT5jZ5JckSnfpj/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789469833091.jpg",\n          "media_file_basename": "1789469833091.jpg",\n          "uid": "attyvksfwtMT5jZ5JckSnfpj",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attyvksfwtMT5jZ5JckSnfpj/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attyvksfwtMT5jZ5JckSnfpj/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attyvksfwtMT5jZ5JckSnfpj/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_rsl_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attR7nnSedoYJcrCMsBXQoBN/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789469859892.jpg",\n          "media_file_basename": "1789469859892.jpg",\n          "uid": "attR7nnSedoYJcrCMsBXQoBN",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attR7nnSedoYJcrCMsBXQoBN/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attR7nnSedoYJcrCMsBXQoBN/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attR7nnSedoYJcrCMsBXQoBN/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_rsl_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attaL2thUkuoHsgVCsBvVDkU/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789469888707.jpg",\n          "media_file_basename": "1789469888707.jpg",\n          "uid": "attaL2thUkuoHsgVCsBvVDkU",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attaL2thUkuoHsgVCsBvVDkU/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attaL2thUkuoHsgVCsBvVDkU/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attaL2thUkuoHsgVCsBvVDkU/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_rsl_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att2d6T2zjqqWkjqXhHWij98/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789469972926.jpg",\n          "media_file_basename": "1789469972926.jpg",\n          "uid": "att2d6T2zjqqWkjqXhHWij98",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att2d6T2zjqqWkjqXhHWij98/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att2d6T2zjqqWkjqXhHWij98/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att2d6T2zjqqWkjqXhHWij98/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_plaque_rsl"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attogNNFYGLPK5jEiX3Basm6/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470017727.jpg",\n          "media_file_basename": "1789470017727.jpg",\n          "uid": "attogNNFYGLPK5jEiX3Basm6",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attogNNFYGLPK5jEiX3Basm6/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attogNNFYGLPK5jEiX3Basm6/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attogNNFYGLPK5jEiX3Basm6/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_prise_rsl_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attuYKLx56zXRpX4Cdtv9BSM/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470048809.jpg",\n          "media_file_basename": "1789470048809.jpg",\n          "uid": "attuYKLx56zXRpX4Cdtv9BSM",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attuYKLx56zXRpX4Cdtv9BSM/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attuYKLx56zXRpX4Cdtv9BSM/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attuYKLx56zXRpX4Cdtv9BSM/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_prise_rsl_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att9tBStppX63D3WMeiyxJrr/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470096329.jpg",\n          "media_file_basename": "1789470096329.jpg",\n          "uid": "att9tBStppX63D3WMeiyxJrr",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att9tBStppX63D3WMeiyxJrr/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att9tBStppX63D3WMeiyxJrr/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att9tBStppX63D3WMeiyxJrr/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_qos_emplacement"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attzEV9QLBrwFoFahZ2idkCA/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470229653.jpg",\n          "media_file_basename": "1789470229653.jpg",\n          "uid": "attzEV9QLBrwFoFahZ2idkCA",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attzEV9QLBrwFoFahZ2idkCA/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attzEV9QLBrwFoFahZ2idkCA/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attzEV9QLBrwFoFahZ2idkCA/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_qos_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attRzAtegfWgFLokwagbrvuk/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470150792.jpg",\n          "media_file_basename": "1789470150792.jpg",\n          "uid": "attRzAtegfWgFLokwagbrvuk",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attRzAtegfWgFLokwagbrvuk/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attRzAtegfWgFLokwagbrvuk/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attRzAtegfWgFLokwagbrvuk/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_qos_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att9ykvfgGoyuvAs2AL8xZXZ/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470247982.jpg",\n          "media_file_basename": "1789470247982.jpg",\n          "uid": "att9ykvfgGoyuvAs2AL8xZXZ",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att9ykvfgGoyuvAs2AL8xZXZ/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att9ykvfgGoyuvAs2AL8xZXZ/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att9ykvfgGoyuvAs2AL8xZXZ/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_plaque_qos"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attHK8t3RNTi5pLmKKbqGbRi/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470210445.jpg",\n          "media_file_basename": "1789470210445.jpg",\n          "uid": "attHK8t3RNTi5pLmKKbqGbRi",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attHK8t3RNTi5pLmKKbqGbRi/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attHK8t3RNTi5pLmKKbqGbRi/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attHK8t3RNTi5pLmKKbqGbRi/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_qos_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atte7LXM9epYGe3THAhLtJNF/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470272829.jpg",\n          "media_file_basename": "1789470272829.jpg",\n          "uid": "atte7LXM9epYGe3THAhLtJNF",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atte7LXM9epYGe3THAhLtJNF/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atte7LXM9epYGe3THAhLtJNF/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atte7LXM9epYGe3THAhLtJNF/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_eth_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attXGCNa6JwKt6AtnehWj6rv/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470291268.jpg",\n          "media_file_basename": "1789470291268.jpg",\n          "uid": "attXGCNa6JwKt6AtnehWj6rv",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attXGCNa6JwKt6AtnehWj6rv/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attXGCNa6JwKt6AtnehWj6rv/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attXGCNa6JwKt6AtnehWj6rv/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_eth_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attfnb6FdpogEtT6gZSk377o/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470317369.jpg",\n          "media_file_basename": "1789470317369.jpg",\n          "uid": "attfnb6FdpogEtT6gZSk377o",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attfnb6FdpogEtT6gZSk377o/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attfnb6FdpogEtT6gZSk377o/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attfnb6FdpogEtT6gZSk377o/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_eth_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atta6dgWuae42gvas5qW5S3k/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470448563.jpg",\n          "media_file_basename": "1789470448563.jpg",\n          "uid": "atta6dgWuae42gvas5qW5S3k",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atta6dgWuae42gvas5qW5S3k/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atta6dgWuae42gvas5qW5S3k/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atta6dgWuae42gvas5qW5S3k/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_eth_4"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attr7w2PqvSuYR5HsdhzD2rW/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470467442.jpg",\n          "media_file_basename": "1789470467442.jpg",\n          "uid": "attr7w2PqvSuYR5HsdhzD2rW",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attr7w2PqvSuYR5HsdhzD2rW/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attr7w2PqvSuYR5HsdhzD2rW/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attr7w2PqvSuYR5HsdhzD2rW/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_prise_qos"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attuo5Lg25JiNGf8GetiwUC3/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470494789.jpg",\n          "media_file_basename": "1789470494789.jpg",\n          "uid": "attuo5Lg25JiNGf8GetiwUC3",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attuo5Lg25JiNGf8GetiwUC3/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attuo5Lg25JiNGf8GetiwUC3/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attuo5Lg25JiNGf8GetiwUC3/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_comm_emplacement"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attCMHkfzjYfZrLdg8JozE6K/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470509224.jpg",\n          "media_file_basename": "1789470509224.jpg",\n          "uid": "attCMHkfzjYfZrLdg8JozE6K",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attCMHkfzjYfZrLdg8JozE6K/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attCMHkfzjYfZrLdg8JozE6K/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attCMHkfzjYfZrLdg8JozE6K/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_comm_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attvjKUhecHhuvgcYQQzW6oC/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470521518.jpg",\n          "media_file_basename": "1789470521518.jpg",\n          "uid": "attvjKUhecHhuvgcYQQzW6oC",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attvjKUhecHhuvgcYQQzW6oC/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attvjKUhecHhuvgcYQQzW6oC/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attvjKUhecHhuvgcYQQzW6oC/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_comm_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attRWWRPBu3ort6RBFgCTte3/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470686734.jpg",\n          "media_file_basename": "1789470686734.jpg",\n          "uid": "attRWWRPBu3ort6RBFgCTte3",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attRWWRPBu3ort6RBFgCTte3/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attRWWRPBu3ort6RBFgCTte3/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attRWWRPBu3ort6RBFgCTte3/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_comm_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attfhd8VuSo4qr97K7aRTef2/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470727856.jpg",\n          "media_file_basename": "1789470727856.jpg",\n          "uid": "attfhd8VuSo4qr97K7aRTef2",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attfhd8VuSo4qr97K7aRTef2/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attfhd8VuSo4qr97K7aRTef2/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attfhd8VuSo4qr97K7aRTef2/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_plaque_comm"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attMvk5XCPyF5D44YBK9rx3K/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789470816782.jpg",\n          "media_file_basename": "1789470816782.jpg",\n          "uid": "attMvk5XCPyF5D44YBK9rx3K",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attMvk5XCPyF5D44YBK9rx3K/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attMvk5XCPyF5D44YBK9rx3K/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attMvk5XCPyF5D44YBK9rx3K/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_prise_comm"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attMAyzoVoznatR4wWakbva3/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789471119203.jpg",\n          "media_file_basename": "1789471119203.jpg",\n          "uid": "attMAyzoVoznatR4wWakbva3",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attMAyzoVoznatR4wWakbva3/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attMAyzoVoznatR4wWakbva3/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attMAyzoVoznatR4wWakbva3/small/",\n          "question_xpath": "preuves_photos/photos_suivi/photo_wifi_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attiHYmUzeFxB4ALyrMRrjk2/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789471140587.jpg",\n          "media_file_basename": "1789471140587.jpg",\n          "uid": "attiHYmUzeFxB4ALyrMRrjk2",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attiHYmUzeFxB4ALyrMRrjk2/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attiHYmUzeFxB4ALyrMRrjk2/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attiHYmUzeFxB4ALyrMRrjk2/small/",\n          "question_xpath": "preuves_photos/photos_suivi/photo_wifi_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attf7RM6tCJuXG9sTaCQ9zqF/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789471244609.jpg",\n          "media_file_basename": "1789471244609.jpg",\n          "uid": "attf7RM6tCJuXG9sTaCQ9zqF",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attf7RM6tCJuXG9sTaCQ9zqF/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attf7RM6tCJuXG9sTaCQ9zqF/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attf7RM6tCJuXG9sTaCQ9zqF/small/",\n          "question_xpath": "conclusion/signature_installateur"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atthgFjdwTMpuTy5Q4HUqCwY/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789472904063.jpg",\n          "media_file_basename": "1789472904063.jpg",\n          "uid": "atthgFjdwTMpuTy5Q4HUqCwY",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atthgFjdwTMpuTy5Q4HUqCwY/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atthgFjdwTMpuTy5Q4HUqCwY/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/atthgFjdwTMpuTy5Q4HUqCwY/small/",\n          "question_xpath": "preuves_photos/photos_suivi/photo_formation_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att7piY2o2ctpB2QGD6L4s6a/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789473465173.jpg",\n          "media_file_basename": "1789473465173.jpg",\n          "uid": "att7piY2o2ctpB2QGD6L4s6a",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att7piY2o2ctpB2QGD6L4s6a/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att7piY2o2ctpB2QGD6L4s6a/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/att7piY2o2ctpB2QGD6L4s6a/small/",\n          "question_xpath": "conclusion/signature_representant_site"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attSk6UbBYtibjXUTLMjAn7N/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789473492836.jpg",\n          "media_file_basename": "1789473492836.jpg",\n          "uid": "attSk6UbBYtibjXUTLMjAn7N",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attSk6UbBYtibjXUTLMjAn7N/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attSk6UbBYtibjXUTLMjAn7N/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attSk6UbBYtibjXUTLMjAn7N/small/",\n          "question_xpath": "conclusion/signature_controleur"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attG2d4PAbbziEPNRm5xWwDv/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/ad876820-b37e-4d62-b9c9-e2f8d52d33ff/1789473558844.jpg",\n          "media_file_basename": "1789473558844.jpg",\n          "uid": "attG2d4PAbbziEPNRm5xWwDv",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attG2d4PAbbziEPNRm5xWwDv/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attG2d4PAbbziEPNRm5xWwDv/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820327995/attachments/attG2d4PAbbziEPNRm5xWwDv/small/",\n          "question_xpath": "preuves_photos/photos_suivi/photo_formation_1"\n        }\n      ],\n      "_status": "submitted_via_web",\n      "_geolocation": [\n        -3.1572484,\n        29.2802048\n      ],\n      "_submission_time": "2026-09-15T12:00:16",\n      "_validation_status": {},\n      "_submitted_by": null\n    }	1	2026-09-15 13:59:07.733603
2	{\n      "_id": 824629047,\n      "formhub/uuid": "7886ad3c396d4257b2e5e65504365b1b",\n      "start": "2026-09-23T11:35:19.190+02:00",\n      "end": "2026-09-23T19:54:23.463+02:00",\n      "date_collecte": "2026-09-23",\n      "appareil": "collect:jLoIDjqEdWF8j26j",\n      "id_collecte": "1ac33cf0-9e2b-47c7-80fb-b1a9b4fc4e46",\n      "identification/province": "p_bubanza_982b3a",\n      "identification/district": "d_bubanza_gihanga_c429b2",\n      "identification/commune": "c_bubanza_gihanga_gihanga_788a0f",\n      "identification/nom_site": "s_bubanza_gihanga_gihanga_kagwema_ii_92a623",\n      "identification/nom_reference": "r_bi_316_gihanga_kagwema_ii_ec1_10304e",\n      "identification/coordonnees_gps": "-3.1448525 29.2764728 841.8 2.9",\n      "equipements/date_installation": "2026-09-23",\n      "equipements/numero_kit": "KIT403371683V58",\n      "equipements/numero_serie_antenne": "4PBA03328528X7K",\n      "equipements/numero_serie_routeur": "W3WV000002920934",\n      "equipements/numero_serie_qos": "H1T0A88018911",\n      "equipements/ssid_wifi": "ECOFO_KAGWEMA_STARLINK",\n      "antenne/ant_batiment_pv": "c",\n      "antenne/ant_zone_degagee": "c",\n      "antenne/ant_fixation": "c",\n      "antenne/ant_ombre_pv": "c",\n      "antenne/ant_boulons": "c",\n      "antenne/ant_orientation": "c",\n      "antenne/ant_terre": "c",\n      "cables/cab_origine": "c",\n      "cables/cab_colliers_uv": "c",\n      "cables/cab_protection": "c",\n      "cables/cab_proprete": "c",\n      "cables/cab_goutte_eau": "c",\n      "cables/cab_etancheite": "c",\n      "routeur_starlink/rsl_local": "c",\n      "routeur_starlink/rsl_abri": "c",\n      "routeur_starlink/rsl_connexion": "c",\n      "routeur_starlink/rsl_alimentation": "c",\n      "routeur_qos/qos_emplacement": "c",\n      "routeur_qos/qos_modele": "c",\n      "routeur_qos/qos_abri": "c",\n      "routeur_qos/longueur_ethernet": "25.0",\n      "routeur_qos/qos_raccordement": "c",\n      "routeur_qos/qos_protection_cable": "c",\n      "routeur_qos/qos_proprete_cable": "c",\n      "routeur_qos/qos_goutte_eau": "c",\n      "routeur_qos/qos_etancheite": "c",\n      "community/emplacement_community": "N/A",\n      "community/community_securite": "na",\n      "community/community_alimentation": "c",\n      "fonctionnement/debit_descendant": "97.0",\n      "fonctionnement/debit_montant": "31.0",\n      "fonctionnement/latence": "33",\n      "fonctionnement/consommation_actuelle": "4",\n      "fonctionnement/quota_abonnement": "50",\n      "fonctionnement/suivi_photos": "c",\n      "fonctionnement/suivi_plateforme": "c",\n      "fonctionnement/suivi_pv": "c",\n      "fonctionnement/suivi_distance": "c",\n      "fonctionnement/suivi_formation": "na",\n      "fonctionnement/nb_personnes_formees": "1",\n      "preuves_photos/photos_generalites/photo_plaque_site": "1790184277266.jpg",\n      "preuves_photos/photos_generalites/photo_batiment_1": "1790176464652.jpg",\n      "preuves_photos/photos_generalites/photo_batiment_2": "1790176443308.jpg",\n      "preuves_photos/photos_antenne/photo_champ_pv": "1790176418331.jpg",\n      "preuves_photos/photos_antenne/photo_antenne_1": "1790176316601.jpg",\n      "preuves_photos/photos_antenne/photo_antenne_2": "1790176290199.jpg",\n      "preuves_photos/photos_antenne/photo_antenne_3": "1790176247233.jpg",\n      "preuves_photos/photos_antenne/photo_antenne_4": "1790176226113.jpg",\n      "preuves_photos/photos_antenne/photo_fixation_1": "1790176203481.jpg",\n      "preuves_photos/photos_antenne/photo_fixation_2": "1790176184373.jpg",\n      "preuves_photos/photos_antenne/photo_fixation_3": "1790176164196.jpg",\n      "preuves_photos/photos_antenne/photo_mise_terre": "1790184154386.jpg",\n      "preuves_photos/photos_antenne/photo_plaque_antenne": "1790176048143.jpg",\n      "preuves_photos/photos_cables/photo_cables_1": "1790176009911.jpg",\n      "preuves_photos/photos_cables/photo_cables_2": "1790175856167.jpg",\n      "preuves_photos/photos_cables/photo_traversee": "1790175578446.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_local_technique": "1790175556829.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_rsl_1": "1790175478986.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_rsl_2": "1790184093512.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_rsl_3": "1790175303206.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_plaque_rsl": "1790175271478.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_prise_rsl_1": "1790175253614.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_prise_rsl_2": "1790175232878.jpg",\n      "preuves_photos/photos_routeur_qos/photo_qos_emplacement": "1790175209179.jpg",\n      "preuves_photos/photos_routeur_qos/photo_qos_1": "1790175185360.jpg",\n      "preuves_photos/photos_routeur_qos/photo_qos_2": "1790175155782.jpg",\n      "preuves_photos/photos_routeur_qos/photo_qos_3": "1790183966389.jpg",\n      "preuves_photos/photos_routeur_qos/photo_plaque_qos": "1790174944476.jpg",\n      "preuves_photos/photos_routeur_qos/photo_eth_1": "1790174911073.jpg",\n      "preuves_photos/photos_routeur_qos/photo_eth_2": "1790174696946.jpg",\n      "preuves_photos/photos_routeur_qos/photo_eth_3": "1790174676772.jpg",\n      "preuves_photos/photos_routeur_qos/photo_eth_4": "1790174646927.jpg",\n      "preuves_photos/photos_routeur_qos/photo_prise_qos": "1790174553279.jpg",\n      "preuves_photos/photos_community/photo_comm_emplacement": "1790174458705.jpg",\n      "preuves_photos/photos_community/photo_comm_1": "1790174422946.jpg",\n      "preuves_photos/photos_community/photo_comm_2": "1790174388724.jpg",\n      "preuves_photos/photos_community/photo_comm_3": "1790174352438.jpg",\n      "preuves_photos/photos_community/photo_plaque_comm": "1790174314565.jpg",\n      "preuves_photos/photos_community/photo_prise_comm": "1790174295087.jpg",\n      "preuves_photos/photos_suivi/photo_wifi_1": "1790185882327.jpg",\n      "preuves_photos/photos_suivi/photo_wifi_2": "1790183873402.jpg",\n      "preuves_photos/photos_suivi/photo_formation_1": "1790185868833.jpg",\n      "preuves_photos/photos_suivi/photo_formation_2": "1790185852057.jpg",\n      "conclusion/nombre_non_conformites": "0",\n      "conclusion/decision_acceptation": "avec_reserves",\n      "conclusion/reserves": "Chercher les couvertures de connecteurs et les gaines pour le c\\u00e2ble starlink sur le toit .",\n      "conclusion/date_limite_correction": "2026-09-30",\n      "conclusion/nom_representant_site": "Bigirindavyi Am\\u00e9d\\u00e9e",\n      "conclusion/fonction_representant_site": "chef de service sant\\u00e9",\n      "conclusion/signature_representant_site": "1790183670523.jpg",\n      "conclusion/installateur": "iradukunda_beni_frey",\n      "conclusion/signature_installateur": "1790183635342.jpg",\n      "conclusion/nom_controleur": "Bigirindavyi Am\\u00e9d\\u00e9e",\n      "conclusion/signature_controleur": "1790183613085.jpg",\n      "__version__": "vreQuTD9KQSfuxHb3GK8rd",\n      "meta/audit": "audit.csv",\n      "meta/instanceID": "uuid:e0b4af43-7443-41ee-9f1e-9fc4ac247c78",\n      "meta/instanceName": "r_bi_316_gihanga_kagwema_ii_ec1_10304e - 2026-09-23",\n      "_xform_id_string": "aw4EnDhsdQoN9Jekj9Q7WV",\n      "_uuid": "e0b4af43-7443-41ee-9f1e-9fc4ac247c78",\n      "meta/rootUuid": "uuid:e0b4af43-7443-41ee-9f1e-9fc4ac247c78",\n      "_attachments": [\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attW8YWUB2zZPMoPJxraAaL2/",\n          "mimetype": "text/comma-separated-values",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/audit.csv",\n          "media_file_basename": "audit.csv",\n          "uid": "attW8YWUB2zZPMoPJxraAaL2",\n          "is_deleted": false,\n          "question_xpath": ""\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attiXcHRQ5RoEN7WtWNZCVxY/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790174295087.jpg",\n          "media_file_basename": "1790174295087.jpg",\n          "uid": "attiXcHRQ5RoEN7WtWNZCVxY",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attiXcHRQ5RoEN7WtWNZCVxY/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attiXcHRQ5RoEN7WtWNZCVxY/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attiXcHRQ5RoEN7WtWNZCVxY/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_prise_comm"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attpCKRHXCkm7oomFHqDm54T/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790174314565.jpg",\n          "media_file_basename": "1790174314565.jpg",\n          "uid": "attpCKRHXCkm7oomFHqDm54T",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attpCKRHXCkm7oomFHqDm54T/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attpCKRHXCkm7oomFHqDm54T/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attpCKRHXCkm7oomFHqDm54T/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_plaque_comm"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att5bhM6Jr3dkeXJ8CnGXMQW/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790174352438.jpg",\n          "media_file_basename": "1790174352438.jpg",\n          "uid": "att5bhM6Jr3dkeXJ8CnGXMQW",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att5bhM6Jr3dkeXJ8CnGXMQW/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att5bhM6Jr3dkeXJ8CnGXMQW/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att5bhM6Jr3dkeXJ8CnGXMQW/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_comm_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attqMtBiHWpYCJKfAyipq4LC/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790174388724.jpg",\n          "media_file_basename": "1790174388724.jpg",\n          "uid": "attqMtBiHWpYCJKfAyipq4LC",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attqMtBiHWpYCJKfAyipq4LC/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attqMtBiHWpYCJKfAyipq4LC/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attqMtBiHWpYCJKfAyipq4LC/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_comm_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attnSomKzVcCojbb8rmU5TQY/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790174422946.jpg",\n          "media_file_basename": "1790174422946.jpg",\n          "uid": "attnSomKzVcCojbb8rmU5TQY",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attnSomKzVcCojbb8rmU5TQY/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attnSomKzVcCojbb8rmU5TQY/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attnSomKzVcCojbb8rmU5TQY/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_comm_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attQtxBLaThtQCQrWE8YtiXH/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790174458705.jpg",\n          "media_file_basename": "1790174458705.jpg",\n          "uid": "attQtxBLaThtQCQrWE8YtiXH",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attQtxBLaThtQCQrWE8YtiXH/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attQtxBLaThtQCQrWE8YtiXH/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attQtxBLaThtQCQrWE8YtiXH/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_comm_emplacement"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attHNAMxZbq8V5Z4DKGAerbY/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790174553279.jpg",\n          "media_file_basename": "1790174553279.jpg",\n          "uid": "attHNAMxZbq8V5Z4DKGAerbY",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attHNAMxZbq8V5Z4DKGAerbY/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attHNAMxZbq8V5Z4DKGAerbY/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attHNAMxZbq8V5Z4DKGAerbY/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_prise_qos"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attxnUZdbBAKMt6Uea9bLumU/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790174646927.jpg",\n          "media_file_basename": "1790174646927.jpg",\n          "uid": "attxnUZdbBAKMt6Uea9bLumU",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attxnUZdbBAKMt6Uea9bLumU/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attxnUZdbBAKMt6Uea9bLumU/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attxnUZdbBAKMt6Uea9bLumU/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_eth_4"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attEmptsjEH26HNbbCgyB6Qt/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790174676772.jpg",\n          "media_file_basename": "1790174676772.jpg",\n          "uid": "attEmptsjEH26HNbbCgyB6Qt",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attEmptsjEH26HNbbCgyB6Qt/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attEmptsjEH26HNbbCgyB6Qt/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attEmptsjEH26HNbbCgyB6Qt/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_eth_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attbHppTWWsNZKpiVQtY7MpA/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790174696946.jpg",\n          "media_file_basename": "1790174696946.jpg",\n          "uid": "attbHppTWWsNZKpiVQtY7MpA",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attbHppTWWsNZKpiVQtY7MpA/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attbHppTWWsNZKpiVQtY7MpA/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attbHppTWWsNZKpiVQtY7MpA/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_eth_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attrHvkyKZRcDVstUThpCDrh/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790174911073.jpg",\n          "media_file_basename": "1790174911073.jpg",\n          "uid": "attrHvkyKZRcDVstUThpCDrh",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attrHvkyKZRcDVstUThpCDrh/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attrHvkyKZRcDVstUThpCDrh/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attrHvkyKZRcDVstUThpCDrh/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_eth_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attUTL2VRjsPitrKh7WQpKBG/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790174944476.jpg",\n          "media_file_basename": "1790174944476.jpg",\n          "uid": "attUTL2VRjsPitrKh7WQpKBG",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attUTL2VRjsPitrKh7WQpKBG/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attUTL2VRjsPitrKh7WQpKBG/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attUTL2VRjsPitrKh7WQpKBG/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_plaque_qos"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attxMHyeYZdu82XUhuR9nLsB/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790175155782.jpg",\n          "media_file_basename": "1790175155782.jpg",\n          "uid": "attxMHyeYZdu82XUhuR9nLsB",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attxMHyeYZdu82XUhuR9nLsB/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attxMHyeYZdu82XUhuR9nLsB/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attxMHyeYZdu82XUhuR9nLsB/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_qos_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/atty8tLrhwdWUaYKX66ThZc9/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790175185360.jpg",\n          "media_file_basename": "1790175185360.jpg",\n          "uid": "atty8tLrhwdWUaYKX66ThZc9",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/atty8tLrhwdWUaYKX66ThZc9/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/atty8tLrhwdWUaYKX66ThZc9/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/atty8tLrhwdWUaYKX66ThZc9/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_qos_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attGTEhSTrSdT7pfMnqZ8y7v/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790175209179.jpg",\n          "media_file_basename": "1790175209179.jpg",\n          "uid": "attGTEhSTrSdT7pfMnqZ8y7v",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attGTEhSTrSdT7pfMnqZ8y7v/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attGTEhSTrSdT7pfMnqZ8y7v/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attGTEhSTrSdT7pfMnqZ8y7v/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_qos_emplacement"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attfJLtbZa9GgoioidfFj5db/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790175232878.jpg",\n          "media_file_basename": "1790175232878.jpg",\n          "uid": "attfJLtbZa9GgoioidfFj5db",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attfJLtbZa9GgoioidfFj5db/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attfJLtbZa9GgoioidfFj5db/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attfJLtbZa9GgoioidfFj5db/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_prise_rsl_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attV8MhHdCb6UDx3h8NhMgDk/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790175253614.jpg",\n          "media_file_basename": "1790175253614.jpg",\n          "uid": "attV8MhHdCb6UDx3h8NhMgDk",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attV8MhHdCb6UDx3h8NhMgDk/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attV8MhHdCb6UDx3h8NhMgDk/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attV8MhHdCb6UDx3h8NhMgDk/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_prise_rsl_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attRguasgTJ2xDJf38QjAhJT/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790175271478.jpg",\n          "media_file_basename": "1790175271478.jpg",\n          "uid": "attRguasgTJ2xDJf38QjAhJT",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attRguasgTJ2xDJf38QjAhJT/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attRguasgTJ2xDJf38QjAhJT/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attRguasgTJ2xDJf38QjAhJT/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_plaque_rsl"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attLgRAHSMu5s7vVK6KZwL3B/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790175303206.jpg",\n          "media_file_basename": "1790175303206.jpg",\n          "uid": "attLgRAHSMu5s7vVK6KZwL3B",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attLgRAHSMu5s7vVK6KZwL3B/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attLgRAHSMu5s7vVK6KZwL3B/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attLgRAHSMu5s7vVK6KZwL3B/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_rsl_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attQrF98J668tHfdX8PsNK9S/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790175478986.jpg",\n          "media_file_basename": "1790175478986.jpg",\n          "uid": "attQrF98J668tHfdX8PsNK9S",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attQrF98J668tHfdX8PsNK9S/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attQrF98J668tHfdX8PsNK9S/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attQrF98J668tHfdX8PsNK9S/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_rsl_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attWmoRgKNY66KXuVDufN2RK/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790175556829.jpg",\n          "media_file_basename": "1790175556829.jpg",\n          "uid": "attWmoRgKNY66KXuVDufN2RK",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attWmoRgKNY66KXuVDufN2RK/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attWmoRgKNY66KXuVDufN2RK/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attWmoRgKNY66KXuVDufN2RK/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_local_technique"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attLdBxQ3b74ShRcqRUNMLRq/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790175578446.jpg",\n          "media_file_basename": "1790175578446.jpg",\n          "uid": "attLdBxQ3b74ShRcqRUNMLRq",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attLdBxQ3b74ShRcqRUNMLRq/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attLdBxQ3b74ShRcqRUNMLRq/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attLdBxQ3b74ShRcqRUNMLRq/small/",\n          "question_xpath": "preuves_photos/photos_cables/photo_traversee"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attPQMZJnPgc3Ya3J8J5Tuuh/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790175856167.jpg",\n          "media_file_basename": "1790175856167.jpg",\n          "uid": "attPQMZJnPgc3Ya3J8J5Tuuh",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attPQMZJnPgc3Ya3J8J5Tuuh/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attPQMZJnPgc3Ya3J8J5Tuuh/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attPQMZJnPgc3Ya3J8J5Tuuh/small/",\n          "question_xpath": "preuves_photos/photos_cables/photo_cables_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attrrEtozqfbms8vt4LSkHy6/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790176009911.jpg",\n          "media_file_basename": "1790176009911.jpg",\n          "uid": "attrrEtozqfbms8vt4LSkHy6",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attrrEtozqfbms8vt4LSkHy6/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attrrEtozqfbms8vt4LSkHy6/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attrrEtozqfbms8vt4LSkHy6/small/",\n          "question_xpath": "preuves_photos/photos_cables/photo_cables_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attHdnx3SmbZbACjp8A8dewG/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790176048143.jpg",\n          "media_file_basename": "1790176048143.jpg",\n          "uid": "attHdnx3SmbZbACjp8A8dewG",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attHdnx3SmbZbACjp8A8dewG/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attHdnx3SmbZbACjp8A8dewG/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attHdnx3SmbZbACjp8A8dewG/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_plaque_antenne"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attMQQJx79FtMz7gS7Yfe4D4/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790176164196.jpg",\n          "media_file_basename": "1790176164196.jpg",\n          "uid": "attMQQJx79FtMz7gS7Yfe4D4",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attMQQJx79FtMz7gS7Yfe4D4/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attMQQJx79FtMz7gS7Yfe4D4/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attMQQJx79FtMz7gS7Yfe4D4/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_fixation_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att7sB7iSHwx7NdQjaMHFJPe/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790176184373.jpg",\n          "media_file_basename": "1790176184373.jpg",\n          "uid": "att7sB7iSHwx7NdQjaMHFJPe",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att7sB7iSHwx7NdQjaMHFJPe/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att7sB7iSHwx7NdQjaMHFJPe/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att7sB7iSHwx7NdQjaMHFJPe/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_fixation_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attwzdFxroKt6tHsYkoFBA7v/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790176203481.jpg",\n          "media_file_basename": "1790176203481.jpg",\n          "uid": "attwzdFxroKt6tHsYkoFBA7v",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attwzdFxroKt6tHsYkoFBA7v/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attwzdFxroKt6tHsYkoFBA7v/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attwzdFxroKt6tHsYkoFBA7v/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_fixation_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attxpSfXyGCJCp9oEtgLjSnU/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790176226113.jpg",\n          "media_file_basename": "1790176226113.jpg",\n          "uid": "attxpSfXyGCJCp9oEtgLjSnU",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attxpSfXyGCJCp9oEtgLjSnU/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attxpSfXyGCJCp9oEtgLjSnU/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attxpSfXyGCJCp9oEtgLjSnU/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_antenne_4"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att7b5U2FuDbsfCvB5baPxLh/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790176247233.jpg",\n          "media_file_basename": "1790176247233.jpg",\n          "uid": "att7b5U2FuDbsfCvB5baPxLh",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att7b5U2FuDbsfCvB5baPxLh/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att7b5U2FuDbsfCvB5baPxLh/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att7b5U2FuDbsfCvB5baPxLh/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_antenne_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attzqXsDW7uAitiE5Qim9gLM/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790176290199.jpg",\n          "media_file_basename": "1790176290199.jpg",\n          "uid": "attzqXsDW7uAitiE5Qim9gLM",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attzqXsDW7uAitiE5Qim9gLM/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attzqXsDW7uAitiE5Qim9gLM/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attzqXsDW7uAitiE5Qim9gLM/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_antenne_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attoskpAjSB5UNqDogu4SsGW/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790176316601.jpg",\n          "media_file_basename": "1790176316601.jpg",\n          "uid": "attoskpAjSB5UNqDogu4SsGW",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attoskpAjSB5UNqDogu4SsGW/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attoskpAjSB5UNqDogu4SsGW/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attoskpAjSB5UNqDogu4SsGW/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_antenne_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attV9LKbnx63zB7KWq3zevhp/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790176418331.jpg",\n          "media_file_basename": "1790176418331.jpg",\n          "uid": "attV9LKbnx63zB7KWq3zevhp",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attV9LKbnx63zB7KWq3zevhp/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attV9LKbnx63zB7KWq3zevhp/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attV9LKbnx63zB7KWq3zevhp/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_champ_pv"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attdrCYXMp5bz3QbVhDFzFA2/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790176443308.jpg",\n          "media_file_basename": "1790176443308.jpg",\n          "uid": "attdrCYXMp5bz3QbVhDFzFA2",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attdrCYXMp5bz3QbVhDFzFA2/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attdrCYXMp5bz3QbVhDFzFA2/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attdrCYXMp5bz3QbVhDFzFA2/small/",\n          "question_xpath": "preuves_photos/photos_generalites/photo_batiment_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attsy38bVsECTf9bHgKBcCU2/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790176464652.jpg",\n          "media_file_basename": "1790176464652.jpg",\n          "uid": "attsy38bVsECTf9bHgKBcCU2",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attsy38bVsECTf9bHgKBcCU2/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attsy38bVsECTf9bHgKBcCU2/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attsy38bVsECTf9bHgKBcCU2/small/",\n          "question_xpath": "preuves_photos/photos_generalites/photo_batiment_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attDVL7aoY2hiLJehAcFCrKB/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790183613085.jpg",\n          "media_file_basename": "1790183613085.jpg",\n          "uid": "attDVL7aoY2hiLJehAcFCrKB",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attDVL7aoY2hiLJehAcFCrKB/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attDVL7aoY2hiLJehAcFCrKB/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attDVL7aoY2hiLJehAcFCrKB/small/",\n          "question_xpath": "conclusion/signature_controleur"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att6MsiGRLdzUQnbE9eJ2Jqm/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790183635342.jpg",\n          "media_file_basename": "1790183635342.jpg",\n          "uid": "att6MsiGRLdzUQnbE9eJ2Jqm",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att6MsiGRLdzUQnbE9eJ2Jqm/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att6MsiGRLdzUQnbE9eJ2Jqm/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att6MsiGRLdzUQnbE9eJ2Jqm/small/",\n          "question_xpath": "conclusion/signature_installateur"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att6bgcLULSTR8dgFxWpGQDP/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790183670523.jpg",\n          "media_file_basename": "1790183670523.jpg",\n          "uid": "att6bgcLULSTR8dgFxWpGQDP",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att6bgcLULSTR8dgFxWpGQDP/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att6bgcLULSTR8dgFxWpGQDP/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/att6bgcLULSTR8dgFxWpGQDP/small/",\n          "question_xpath": "conclusion/signature_representant_site"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attCimGsEHYXeqTGNWMYJFyK/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790183873402.jpg",\n          "media_file_basename": "1790183873402.jpg",\n          "uid": "attCimGsEHYXeqTGNWMYJFyK",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attCimGsEHYXeqTGNWMYJFyK/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attCimGsEHYXeqTGNWMYJFyK/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attCimGsEHYXeqTGNWMYJFyK/small/",\n          "question_xpath": "preuves_photos/photos_suivi/photo_wifi_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attXrVDbyodfQmjrtzqqCpZs/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790183966389.jpg",\n          "media_file_basename": "1790183966389.jpg",\n          "uid": "attXrVDbyodfQmjrtzqqCpZs",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attXrVDbyodfQmjrtzqqCpZs/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attXrVDbyodfQmjrtzqqCpZs/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attXrVDbyodfQmjrtzqqCpZs/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_qos_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attmup5kJF6ZhkjvteiyAFSx/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790184093512.jpg",\n          "media_file_basename": "1790184093512.jpg",\n          "uid": "attmup5kJF6ZhkjvteiyAFSx",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attmup5kJF6ZhkjvteiyAFSx/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attmup5kJF6ZhkjvteiyAFSx/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attmup5kJF6ZhkjvteiyAFSx/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_rsl_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attqXe5WjJbBmSCt8R9hKuhi/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790184154386.jpg",\n          "media_file_basename": "1790184154386.jpg",\n          "uid": "attqXe5WjJbBmSCt8R9hKuhi",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attqXe5WjJbBmSCt8R9hKuhi/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attqXe5WjJbBmSCt8R9hKuhi/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attqXe5WjJbBmSCt8R9hKuhi/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_mise_terre"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attBPk3AYfHXMP9BGkyi9XUL/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790184277266.jpg",\n          "media_file_basename": "1790184277266.jpg",\n          "uid": "attBPk3AYfHXMP9BGkyi9XUL",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attBPk3AYfHXMP9BGkyi9XUL/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attBPk3AYfHXMP9BGkyi9XUL/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attBPk3AYfHXMP9BGkyi9XUL/small/",\n          "question_xpath": "preuves_photos/photos_generalites/photo_plaque_site"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attfDqrr3FsegTHHMHqbPMnp/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790185852057.jpg",\n          "media_file_basename": "1790185852057.jpg",\n          "uid": "attfDqrr3FsegTHHMHqbPMnp",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attfDqrr3FsegTHHMHqbPMnp/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attfDqrr3FsegTHHMHqbPMnp/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attfDqrr3FsegTHHMHqbPMnp/small/",\n          "question_xpath": "preuves_photos/photos_suivi/photo_formation_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attDWB8HXpdhmGKeJNq6booU/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790185868833.jpg",\n          "media_file_basename": "1790185868833.jpg",\n          "uid": "attDWB8HXpdhmGKeJNq6booU",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attDWB8HXpdhmGKeJNq6booU/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attDWB8HXpdhmGKeJNq6booU/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attDWB8HXpdhmGKeJNq6booU/small/",\n          "question_xpath": "preuves_photos/photos_suivi/photo_formation_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attatLUKM82yQuoM98d77VQL/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/e0b4af43-7443-41ee-9f1e-9fc4ac247c78/1790185882327.jpg",\n          "media_file_basename": "1790185882327.jpg",\n          "uid": "attatLUKM82yQuoM98d77VQL",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attatLUKM82yQuoM98d77VQL/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attatLUKM82yQuoM98d77VQL/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/824629047/attachments/attatLUKM82yQuoM98d77VQL/small/",\n          "question_xpath": "preuves_photos/photos_suivi/photo_wifi_1"\n        }\n      ],\n      "_status": "submitted_via_web",\n      "_geolocation": [\n        -3.1448525,\n        29.2764728\n      ],\n      "_submission_time": "2026-09-23T17:54:28",\n      "_validation_status": {},\n      "_submitted_by": null\n    }	1	2026-09-15 16:47:07.733603
3	{\n      "_id": 820466188,\n      "formhub/uuid": "7886ad3c396d4257b2e5e65504365b1b",\n      "start": "2026-09-15T16:32:16.123+02:00",\n      "end": "2026-09-15T23:54:01.468+02:00",\n      "date_collecte": "2026-09-15",\n      "appareil": "collect:jLoIDjqEdWF8j26j",\n      "id_collecte": "256d12fc-18e1-46cc-b6d7-8c43285bb257",\n      "identification/province": "p_ngozi_2f2987",\n      "identification/district": "d_ngozi_bds_ngozi_380ca4",\n      "identification/commune": "c_ngozi_bds_ngozi_ngozi_8a3006",\n      "identification/nom_site": "s_ngozi_bds_ngozi_ngozi_cds_mugomera_a41f86",\n      "identification/nom_reference": "r_bi_236_ngozi_mugomera_fosa2_3e76b4",\n      "identification/coordonnees_gps": "-2.9806432 29.8988267 1560.300048828125 4.25",\n      "equipements/date_installation": "2026-09-15",\n      "equipements/numero_kit": "KIT403371743ZVN",\n      "equipements/numero_serie_antenne": "4PBA03328691RMB",\n      "equipements/numero_serie_routeur": "W3WV000002815700",\n      "equipements/numero_serie_qos": "H1RUB9M005543",\n      "equipements/ssid_wifi": "Mugomera Starlink",\n      "antenne/ant_batiment_pv": "c",\n      "antenne/ant_zone_degagee": "c",\n      "antenne/ant_fixation": "c",\n      "antenne/ant_ombre_pv": "c",\n      "antenne/ant_boulons": "c",\n      "antenne/ant_orientation": "c",\n      "antenne/ant_terre": "c",\n      "cables/cab_origine": "c",\n      "cables/cab_colliers_uv": "c",\n      "cables/cab_protection": "c",\n      "cables/cab_proprete": "c",\n      "cables/cab_goutte_eau": "c",\n      "cables/cab_etancheite": "c",\n      "routeur_starlink/rsl_local": "nc",\n      "routeur_starlink/rsl_local_obs": "Dans l'autre bureau puisqu'il n'y avait pas de multiprise dans le local technique.",\n      "routeur_starlink/rsl_abri": "c",\n      "routeur_starlink/rsl_connexion": "c",\n      "routeur_starlink/rsl_alimentation": "nc",\n      "routeur_starlink/rsl_alimentation_obs": "Branch\\u00e9 sur une prise de l'autre bureau ",\n      "routeur_qos/qos_emplacement": "nc",\n      "routeur_qos/qos_emplacement_obs": "Comme il n'y avait pas de multiprise au CDS on l'a mis l\\u00e0 o\\u00f9 \\u00e7a va faciliter l'adaptation du c\\u00e2ble starlink et \\u00e9tendre la connexion par un autre point d'acc\\u00e8s pour couvrir tout le site.",\n      "routeur_qos/qos_modele": "nc",\n      "routeur_qos/qos_modele_obs": "RG-EG105GW(T)",\n      "routeur_qos/qos_abri": "c",\n      "routeur_qos/longueur_ethernet": "25.0",\n      "routeur_qos/qos_raccordement": "c",\n      "routeur_qos/qos_protection_cable": "c",\n      "routeur_qos/qos_proprete_cable": "c",\n      "routeur_qos/qos_goutte_eau": "c",\n      "routeur_qos/qos_etancheite": "c",\n      "community/emplacement_community": "A l'entr\\u00e9e du CDS",\n      "community/community_securite": "c",\n      "community/community_alimentation": "c",\n      "fonctionnement/debit_descendant": "305.0",\n      "fonctionnement/debit_montant": "53.0",\n      "fonctionnement/latence": "32",\n      "fonctionnement/consommation_actuelle": "3",\n      "fonctionnement/quota_abonnement": "100",\n      "fonctionnement/suivi_photos": "c",\n      "fonctionnement/suivi_plateforme": "c",\n      "fonctionnement/suivi_pv": "c",\n      "fonctionnement/suivi_distance": "c",\n      "fonctionnement/suivi_formation": "c",\n      "fonctionnement/nb_personnes_formees": "1",\n      "preuves_photos/photos_generalites/photo_plaque_site": "1789491736024.jpg",\n      "preuves_photos/photos_generalites/photo_batiment_1": "1789491697908.jpg",\n      "preuves_photos/photos_generalites/photo_batiment_2": "1789487853867.jpg",\n      "preuves_photos/photos_antenne/photo_champ_pv": "1789487488872.jpg",\n      "preuves_photos/photos_antenne/photo_antenne_1": "1789487417193.jpg",\n      "preuves_photos/photos_antenne/photo_antenne_2": "1789487388061.jpg",\n      "preuves_photos/photos_antenne/photo_antenne_3": "1789487356170.jpg",\n      "preuves_photos/photos_antenne/photo_antenne_4": "1789487314866.jpg",\n      "preuves_photos/photos_antenne/photo_fixation_1": "1789487284900.jpg",\n      "preuves_photos/photos_antenne/photo_fixation_2": "1789487255868.jpg",\n      "preuves_photos/photos_antenne/photo_fixation_3": "1789487232490.jpg",\n      "preuves_photos/photos_antenne/photo_mise_terre": "1789487991267.jpg",\n      "preuves_photos/photos_antenne/photo_plaque_antenne": "1789506806547.jpg",\n      "preuves_photos/photos_cables/photo_cables_1": "1789487128983.jpg",\n      "preuves_photos/photos_cables/photo_cables_2": "1789491613692.jpg",\n      "preuves_photos/photos_cables/photo_traversee": "1789491590863.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_local_technique": "1789491555748.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_rsl_1": "1789491528253.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_rsl_2": "1789491480487.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_rsl_3": "1789488981070.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_plaque_rsl": "1789488942828.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_prise_rsl_1": "1789488896765.jpg",\n      "preuves_photos/photos_routeur_starlink/photo_prise_rsl_2": "1789488876318.jpg",\n      "preuves_photos/photos_routeur_qos/photo_qos_emplacement": "1789488852437.jpg",\n      "preuves_photos/photos_routeur_qos/photo_qos_1": "1789488812892.jpg",\n      "preuves_photos/photos_routeur_qos/photo_qos_2": "1789488777968.jpg",\n      "preuves_photos/photos_routeur_qos/photo_qos_3": "1789488744595.jpg",\n      "preuves_photos/photos_routeur_qos/photo_plaque_qos": "1789488720665.jpg",\n      "preuves_photos/photos_routeur_qos/photo_eth_1": "1789488698003.jpg",\n      "preuves_photos/photos_routeur_qos/photo_eth_2": "1789488674864.jpg",\n      "preuves_photos/photos_routeur_qos/photo_eth_3": "1789488653169.jpg",\n      "preuves_photos/photos_routeur_qos/photo_eth_4": "1789488633406.jpg",\n      "preuves_photos/photos_routeur_qos/photo_prise_qos": "1789488614167.jpg",\n      "preuves_photos/photos_community/photo_comm_emplacement": "1789488590912.jpg",\n      "preuves_photos/photos_community/photo_comm_1": "1789488563694.jpg",\n      "preuves_photos/photos_community/photo_comm_2": "1789488472541.jpg",\n      "preuves_photos/photos_community/photo_comm_3": "1789488388225.jpg",\n      "preuves_photos/photos_community/photo_plaque_comm": "1789488353624.jpg",\n      "preuves_photos/photos_community/photo_prise_comm": "1789488258595.jpg",\n      "preuves_photos/photos_suivi/photo_wifi_1": "1789491418968.jpg",\n      "preuves_photos/photos_suivi/photo_wifi_2": "1789491350998.jpg",\n      "preuves_photos/photos_suivi/photo_formation_1": "1789491313900.jpg",\n      "preuves_photos/photos_suivi/photo_formation_2": "1789491300542.jpg",\n      "conclusion/nombre_non_conformites": "4",\n      "conclusion/modifications_apporter": "Regarder si les points d'acc\\u00e8s d'Open clinic peuvent \\u00eatre adapt\\u00e9s au r\\u00e9seau mis en place.",\n      "conclusion/decision_acceptation": "acceptee",\n      "conclusion/nom_representant_site": "Arakaza Richard",\n      "conclusion/fonction_representant_site": "Titulaire du CDS",\n      "conclusion/signature_representant_site": "1789491128900.jpg",\n      "conclusion/installateur": "iradukunda_beni_frey",\n      "conclusion/signature_installateur": "1789491141977.jpg",\n      "conclusion/nom_controleur": "Arakaza Richard",\n      "conclusion/signature_controleur": "1789491190370.jpg",\n      "__version__": "vreQuTD9KQSfuxHb3GK8rd",\n      "meta/audit": "audit.csv",\n      "meta/instanceID": "uuid:31427b9b-2d71-49d3-ada1-9f5c843a142f",\n      "meta/instanceName": "r_bi_236_ngozi_mugomera_fosa2_3e76b4 - 2026-09-15",\n      "_xform_id_string": "aw4EnDhsdQoN9Jekj9Q7WV",\n      "_uuid": "31427b9b-2d71-49d3-ada1-9f5c843a142f",\n      "meta/rootUuid": "uuid:31427b9b-2d71-49d3-ada1-9f5c843a142f",\n      "_attachments": [\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att2LDDKG5FpJk8zKzdgp54B/",\n          "mimetype": "text/comma-separated-values",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/audit.csv",\n          "media_file_basename": "audit.csv",\n          "uid": "att2LDDKG5FpJk8zKzdgp54B",\n          "is_deleted": false,\n          "question_xpath": ""\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attnRmyXwx8dtyAS22jd44Gc/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789487128983.jpg",\n          "media_file_basename": "1789487128983.jpg",\n          "uid": "attnRmyXwx8dtyAS22jd44Gc",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attnRmyXwx8dtyAS22jd44Gc/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attnRmyXwx8dtyAS22jd44Gc/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attnRmyXwx8dtyAS22jd44Gc/small/",\n          "question_xpath": "preuves_photos/photos_cables/photo_cables_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attsHqNCaXK6BuKHttZgmhAz/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789487232490.jpg",\n          "media_file_basename": "1789487232490.jpg",\n          "uid": "attsHqNCaXK6BuKHttZgmhAz",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attsHqNCaXK6BuKHttZgmhAz/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attsHqNCaXK6BuKHttZgmhAz/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attsHqNCaXK6BuKHttZgmhAz/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_fixation_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attkH6M22fs2W5FmzFHCGuuf/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789487255868.jpg",\n          "media_file_basename": "1789487255868.jpg",\n          "uid": "attkH6M22fs2W5FmzFHCGuuf",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attkH6M22fs2W5FmzFHCGuuf/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attkH6M22fs2W5FmzFHCGuuf/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attkH6M22fs2W5FmzFHCGuuf/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_fixation_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attwMx4u5ap67h8WoUsHmiHH/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789487284900.jpg",\n          "media_file_basename": "1789487284900.jpg",\n          "uid": "attwMx4u5ap67h8WoUsHmiHH",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attwMx4u5ap67h8WoUsHmiHH/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attwMx4u5ap67h8WoUsHmiHH/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attwMx4u5ap67h8WoUsHmiHH/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_fixation_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attiRKsufmc3k6Bnh5YugPsd/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789487314866.jpg",\n          "media_file_basename": "1789487314866.jpg",\n          "uid": "attiRKsufmc3k6Bnh5YugPsd",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attiRKsufmc3k6Bnh5YugPsd/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attiRKsufmc3k6Bnh5YugPsd/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attiRKsufmc3k6Bnh5YugPsd/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_antenne_4"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attqWRPrzL78oVBbPaYFtUb4/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789487356170.jpg",\n          "media_file_basename": "1789487356170.jpg",\n          "uid": "attqWRPrzL78oVBbPaYFtUb4",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attqWRPrzL78oVBbPaYFtUb4/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attqWRPrzL78oVBbPaYFtUb4/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attqWRPrzL78oVBbPaYFtUb4/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_antenne_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attnh6Wq6FZBEbymxuMgNUAQ/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789487388061.jpg",\n          "media_file_basename": "1789487388061.jpg",\n          "uid": "attnh6Wq6FZBEbymxuMgNUAQ",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attnh6Wq6FZBEbymxuMgNUAQ/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attnh6Wq6FZBEbymxuMgNUAQ/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attnh6Wq6FZBEbymxuMgNUAQ/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_antenne_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attsDYCpyQtcmFza8UhXnn5o/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789487417193.jpg",\n          "media_file_basename": "1789487417193.jpg",\n          "uid": "attsDYCpyQtcmFza8UhXnn5o",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attsDYCpyQtcmFza8UhXnn5o/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attsDYCpyQtcmFza8UhXnn5o/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attsDYCpyQtcmFza8UhXnn5o/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_antenne_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attNRngjkRAdaQdco73QEwyF/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789487488872.jpg",\n          "media_file_basename": "1789487488872.jpg",\n          "uid": "attNRngjkRAdaQdco73QEwyF",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attNRngjkRAdaQdco73QEwyF/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attNRngjkRAdaQdco73QEwyF/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attNRngjkRAdaQdco73QEwyF/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_champ_pv"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att9sg8wyEGNekvnMrLRuKZp/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789487853867.jpg",\n          "media_file_basename": "1789487853867.jpg",\n          "uid": "att9sg8wyEGNekvnMrLRuKZp",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att9sg8wyEGNekvnMrLRuKZp/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att9sg8wyEGNekvnMrLRuKZp/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att9sg8wyEGNekvnMrLRuKZp/small/",\n          "question_xpath": "preuves_photos/photos_generalites/photo_batiment_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attPK5Jheyf2MBmqgr8JknmQ/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789487991267.jpg",\n          "media_file_basename": "1789487991267.jpg",\n          "uid": "attPK5Jheyf2MBmqgr8JknmQ",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attPK5Jheyf2MBmqgr8JknmQ/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attPK5Jheyf2MBmqgr8JknmQ/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attPK5Jheyf2MBmqgr8JknmQ/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_mise_terre"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att7jFASLAZn8u8p45ihNGw8/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488258595.jpg",\n          "media_file_basename": "1789488258595.jpg",\n          "uid": "att7jFASLAZn8u8p45ihNGw8",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att7jFASLAZn8u8p45ihNGw8/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att7jFASLAZn8u8p45ihNGw8/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att7jFASLAZn8u8p45ihNGw8/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_prise_comm"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att3QJfmkaGBSuuuFw3NHVz5/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488353624.jpg",\n          "media_file_basename": "1789488353624.jpg",\n          "uid": "att3QJfmkaGBSuuuFw3NHVz5",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att3QJfmkaGBSuuuFw3NHVz5/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att3QJfmkaGBSuuuFw3NHVz5/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att3QJfmkaGBSuuuFw3NHVz5/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_plaque_comm"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attduSpRGcArpZ7P3RExvDcF/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488388225.jpg",\n          "media_file_basename": "1789488388225.jpg",\n          "uid": "attduSpRGcArpZ7P3RExvDcF",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attduSpRGcArpZ7P3RExvDcF/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attduSpRGcArpZ7P3RExvDcF/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attduSpRGcArpZ7P3RExvDcF/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_comm_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attYv8oNoizsZPoAdEAFgkdN/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488472541.jpg",\n          "media_file_basename": "1789488472541.jpg",\n          "uid": "attYv8oNoizsZPoAdEAFgkdN",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attYv8oNoizsZPoAdEAFgkdN/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attYv8oNoizsZPoAdEAFgkdN/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attYv8oNoizsZPoAdEAFgkdN/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_comm_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attj6XTvn9tGankFXGU9ReA7/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488563694.jpg",\n          "media_file_basename": "1789488563694.jpg",\n          "uid": "attj6XTvn9tGankFXGU9ReA7",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attj6XTvn9tGankFXGU9ReA7/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attj6XTvn9tGankFXGU9ReA7/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attj6XTvn9tGankFXGU9ReA7/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_comm_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attG2spvLckFnsbRDjk4itUc/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488590912.jpg",\n          "media_file_basename": "1789488590912.jpg",\n          "uid": "attG2spvLckFnsbRDjk4itUc",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attG2spvLckFnsbRDjk4itUc/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attG2spvLckFnsbRDjk4itUc/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attG2spvLckFnsbRDjk4itUc/small/",\n          "question_xpath": "preuves_photos/photos_community/photo_comm_emplacement"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attFmj3NgdPjDhLxTyq2dyUi/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488614167.jpg",\n          "media_file_basename": "1789488614167.jpg",\n          "uid": "attFmj3NgdPjDhLxTyq2dyUi",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attFmj3NgdPjDhLxTyq2dyUi/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attFmj3NgdPjDhLxTyq2dyUi/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attFmj3NgdPjDhLxTyq2dyUi/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_prise_qos"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attpprBn7oKxKEDBPScSyxdN/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488633406.jpg",\n          "media_file_basename": "1789488633406.jpg",\n          "uid": "attpprBn7oKxKEDBPScSyxdN",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attpprBn7oKxKEDBPScSyxdN/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attpprBn7oKxKEDBPScSyxdN/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attpprBn7oKxKEDBPScSyxdN/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_eth_4"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att9EMGtZVxMobLdE3XJY5im/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488653169.jpg",\n          "media_file_basename": "1789488653169.jpg",\n          "uid": "att9EMGtZVxMobLdE3XJY5im",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att9EMGtZVxMobLdE3XJY5im/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att9EMGtZVxMobLdE3XJY5im/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att9EMGtZVxMobLdE3XJY5im/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_eth_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attN8d4dkCCuvipHK7m9LBwX/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488674864.jpg",\n          "media_file_basename": "1789488674864.jpg",\n          "uid": "attN8d4dkCCuvipHK7m9LBwX",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attN8d4dkCCuvipHK7m9LBwX/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attN8d4dkCCuvipHK7m9LBwX/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attN8d4dkCCuvipHK7m9LBwX/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_eth_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attkckg793xh8PeqgjBp4pQ6/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488698003.jpg",\n          "media_file_basename": "1789488698003.jpg",\n          "uid": "attkckg793xh8PeqgjBp4pQ6",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attkckg793xh8PeqgjBp4pQ6/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attkckg793xh8PeqgjBp4pQ6/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attkckg793xh8PeqgjBp4pQ6/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_eth_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/atthggeLcLfKbcEDHrsZi9Sb/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488720665.jpg",\n          "media_file_basename": "1789488720665.jpg",\n          "uid": "atthggeLcLfKbcEDHrsZi9Sb",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/atthggeLcLfKbcEDHrsZi9Sb/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/atthggeLcLfKbcEDHrsZi9Sb/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/atthggeLcLfKbcEDHrsZi9Sb/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_plaque_qos"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attWfrRFY5QCXPXbjxwYfSjM/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488744595.jpg",\n          "media_file_basename": "1789488744595.jpg",\n          "uid": "attWfrRFY5QCXPXbjxwYfSjM",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attWfrRFY5QCXPXbjxwYfSjM/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attWfrRFY5QCXPXbjxwYfSjM/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attWfrRFY5QCXPXbjxwYfSjM/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_qos_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attAVZvuFRL6pQVsJqjYiMob/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488777968.jpg",\n          "media_file_basename": "1789488777968.jpg",\n          "uid": "attAVZvuFRL6pQVsJqjYiMob",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attAVZvuFRL6pQVsJqjYiMob/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attAVZvuFRL6pQVsJqjYiMob/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attAVZvuFRL6pQVsJqjYiMob/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_qos_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attPBT2GMfKgX2XRxtL4SWA2/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488812892.jpg",\n          "media_file_basename": "1789488812892.jpg",\n          "uid": "attPBT2GMfKgX2XRxtL4SWA2",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attPBT2GMfKgX2XRxtL4SWA2/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attPBT2GMfKgX2XRxtL4SWA2/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attPBT2GMfKgX2XRxtL4SWA2/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_qos_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attkD2hhzvAvRmErS6J3AVcb/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488852437.jpg",\n          "media_file_basename": "1789488852437.jpg",\n          "uid": "attkD2hhzvAvRmErS6J3AVcb",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attkD2hhzvAvRmErS6J3AVcb/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attkD2hhzvAvRmErS6J3AVcb/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attkD2hhzvAvRmErS6J3AVcb/small/",\n          "question_xpath": "preuves_photos/photos_routeur_qos/photo_qos_emplacement"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att6epVg45znoFHGwVy8S8o2/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488876318.jpg",\n          "media_file_basename": "1789488876318.jpg",\n          "uid": "att6epVg45znoFHGwVy8S8o2",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att6epVg45znoFHGwVy8S8o2/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att6epVg45znoFHGwVy8S8o2/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att6epVg45znoFHGwVy8S8o2/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_prise_rsl_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attb6A4Fd3ryfRwYtwbHyBtb/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488896765.jpg",\n          "media_file_basename": "1789488896765.jpg",\n          "uid": "attb6A4Fd3ryfRwYtwbHyBtb",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attb6A4Fd3ryfRwYtwbHyBtb/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attb6A4Fd3ryfRwYtwbHyBtb/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attb6A4Fd3ryfRwYtwbHyBtb/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_prise_rsl_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attXks8YBB9QHABLGQ9emAMB/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488942828.jpg",\n          "media_file_basename": "1789488942828.jpg",\n          "uid": "attXks8YBB9QHABLGQ9emAMB",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attXks8YBB9QHABLGQ9emAMB/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attXks8YBB9QHABLGQ9emAMB/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attXks8YBB9QHABLGQ9emAMB/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_plaque_rsl"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attehwdgJs3JqrA8erid3ngd/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789488981070.jpg",\n          "media_file_basename": "1789488981070.jpg",\n          "uid": "attehwdgJs3JqrA8erid3ngd",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attehwdgJs3JqrA8erid3ngd/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attehwdgJs3JqrA8erid3ngd/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attehwdgJs3JqrA8erid3ngd/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_rsl_3"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attxGw6p6FSJFwQx6hpUsPTQ/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789491128900.jpg",\n          "media_file_basename": "1789491128900.jpg",\n          "uid": "attxGw6p6FSJFwQx6hpUsPTQ",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attxGw6p6FSJFwQx6hpUsPTQ/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attxGw6p6FSJFwQx6hpUsPTQ/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attxGw6p6FSJFwQx6hpUsPTQ/small/",\n          "question_xpath": "conclusion/signature_representant_site"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/atteaweWMN23Nb2VjbFJ6LGB/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789491141977.jpg",\n          "media_file_basename": "1789491141977.jpg",\n          "uid": "atteaweWMN23Nb2VjbFJ6LGB",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/atteaweWMN23Nb2VjbFJ6LGB/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/atteaweWMN23Nb2VjbFJ6LGB/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/atteaweWMN23Nb2VjbFJ6LGB/small/",\n          "question_xpath": "conclusion/signature_installateur"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attxKzTsRKMd2rzGG46Q7vif/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789491190370.jpg",\n          "media_file_basename": "1789491190370.jpg",\n          "uid": "attxKzTsRKMd2rzGG46Q7vif",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attxKzTsRKMd2rzGG46Q7vif/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attxKzTsRKMd2rzGG46Q7vif/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attxKzTsRKMd2rzGG46Q7vif/small/",\n          "question_xpath": "conclusion/signature_controleur"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attUWZC9AkhDEkCtKdJ2Y2YF/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789491300542.jpg",\n          "media_file_basename": "1789491300542.jpg",\n          "uid": "attUWZC9AkhDEkCtKdJ2Y2YF",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attUWZC9AkhDEkCtKdJ2Y2YF/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attUWZC9AkhDEkCtKdJ2Y2YF/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attUWZC9AkhDEkCtKdJ2Y2YF/small/",\n          "question_xpath": "preuves_photos/photos_suivi/photo_formation_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attvtPJV9yqemRAnL7Yx3cet/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789491313900.jpg",\n          "media_file_basename": "1789491313900.jpg",\n          "uid": "attvtPJV9yqemRAnL7Yx3cet",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attvtPJV9yqemRAnL7Yx3cet/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attvtPJV9yqemRAnL7Yx3cet/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attvtPJV9yqemRAnL7Yx3cet/small/",\n          "question_xpath": "preuves_photos/photos_suivi/photo_formation_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attsaYtZhpxvaVq9Bg7gvpw8/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789491350998.jpg",\n          "media_file_basename": "1789491350998.jpg",\n          "uid": "attsaYtZhpxvaVq9Bg7gvpw8",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attsaYtZhpxvaVq9Bg7gvpw8/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attsaYtZhpxvaVq9Bg7gvpw8/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attsaYtZhpxvaVq9Bg7gvpw8/small/",\n          "question_xpath": "preuves_photos/photos_suivi/photo_wifi_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attQrfB3mGeVPK8WXd57v6T4/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789491418968.jpg",\n          "media_file_basename": "1789491418968.jpg",\n          "uid": "attQrfB3mGeVPK8WXd57v6T4",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attQrfB3mGeVPK8WXd57v6T4/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attQrfB3mGeVPK8WXd57v6T4/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attQrfB3mGeVPK8WXd57v6T4/small/",\n          "question_xpath": "preuves_photos/photos_suivi/photo_wifi_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attiVXemmvtbAgC3Y8XKPGv9/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789491480487.jpg",\n          "media_file_basename": "1789491480487.jpg",\n          "uid": "attiVXemmvtbAgC3Y8XKPGv9",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attiVXemmvtbAgC3Y8XKPGv9/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attiVXemmvtbAgC3Y8XKPGv9/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attiVXemmvtbAgC3Y8XKPGv9/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_rsl_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attbjwzCWQF4JBcLTazV3WXJ/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789491528253.jpg",\n          "media_file_basename": "1789491528253.jpg",\n          "uid": "attbjwzCWQF4JBcLTazV3WXJ",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attbjwzCWQF4JBcLTazV3WXJ/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attbjwzCWQF4JBcLTazV3WXJ/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attbjwzCWQF4JBcLTazV3WXJ/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_rsl_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attYo5XPDkpCqEJy59kjvhxg/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789491555748.jpg",\n          "media_file_basename": "1789491555748.jpg",\n          "uid": "attYo5XPDkpCqEJy59kjvhxg",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attYo5XPDkpCqEJy59kjvhxg/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attYo5XPDkpCqEJy59kjvhxg/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attYo5XPDkpCqEJy59kjvhxg/small/",\n          "question_xpath": "preuves_photos/photos_routeur_starlink/photo_local_technique"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/atttEuy2eZxTzW6BZ5JE4bPB/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789491590863.jpg",\n          "media_file_basename": "1789491590863.jpg",\n          "uid": "atttEuy2eZxTzW6BZ5JE4bPB",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/atttEuy2eZxTzW6BZ5JE4bPB/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/atttEuy2eZxTzW6BZ5JE4bPB/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/atttEuy2eZxTzW6BZ5JE4bPB/small/",\n          "question_xpath": "preuves_photos/photos_cables/photo_traversee"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att977A5Lvwtcm7M7fBDbh6p/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789491613692.jpg",\n          "media_file_basename": "1789491613692.jpg",\n          "uid": "att977A5Lvwtcm7M7fBDbh6p",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att977A5Lvwtcm7M7fBDbh6p/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att977A5Lvwtcm7M7fBDbh6p/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/att977A5Lvwtcm7M7fBDbh6p/small/",\n          "question_xpath": "preuves_photos/photos_cables/photo_cables_2"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attcsbhALH7SDaq826zSX4tL/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789491697908.jpg",\n          "media_file_basename": "1789491697908.jpg",\n          "uid": "attcsbhALH7SDaq826zSX4tL",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attcsbhALH7SDaq826zSX4tL/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attcsbhALH7SDaq826zSX4tL/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attcsbhALH7SDaq826zSX4tL/small/",\n          "question_xpath": "preuves_photos/photos_generalites/photo_batiment_1"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attApAFVNvvnmTWG7FP23We6/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789491736024.jpg",\n          "media_file_basename": "1789491736024.jpg",\n          "uid": "attApAFVNvvnmTWG7FP23We6",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attApAFVNvvnmTWG7FP23We6/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attApAFVNvvnmTWG7FP23We6/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attApAFVNvvnmTWG7FP23We6/small/",\n          "question_xpath": "preuves_photos/photos_generalites/photo_plaque_site"\n        },\n        {\n          "download_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attP9AWx7MVHuBa9zUKzbeBf/",\n          "mimetype": "image/jpeg",\n          "filename": "starlink/attachments/7886ad3c396d4257b2e5e65504365b1b/31427b9b-2d71-49d3-ada1-9f5c843a142f/1789506806547.jpg",\n          "media_file_basename": "1789506806547.jpg",\n          "uid": "attP9AWx7MVHuBa9zUKzbeBf",\n          "is_deleted": false,\n          "download_large_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attP9AWx7MVHuBa9zUKzbeBf/large/",\n          "download_medium_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attP9AWx7MVHuBa9zUKzbeBf/medium/",\n          "download_small_url": "https://eu.kobotoolbox.org/api/v2/assets/aw4EnDhsdQoN9Jekj9Q7WV/data/820466188/attachments/attP9AWx7MVHuBa9zUKzbeBf/small/",\n          "question_xpath": "preuves_photos/photos_antenne/photo_plaque_antenne"\n        }\n      ],\n      "_status": "submitted_via_web",\n      "_geolocation": [\n        -2.9806432,\n        29.8988267\n      ],\n      "_submission_time": "2026-09-15T21:54:09",\n      "_validation_status": {},\n      "_submitted_by": null\n    }	1	2026-09-15 23:54:34.733603
\.


--
-- TOC entry 5125 (class 0 OID 69302)
-- Dependencies: 743
-- Data for Name: journal_audit; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.journal_audit (audit_id, fiche_id, entite, entite_id, action, ancienne_valeur, nouvelle_valeur, auteur, appareil, adresse_ip, effectue_at) FROM stdin;
7	29	fiche_acceptation	29	INSERT	\N	{"source": "odk_auto"}	traitement_auto	collect:r95AAMZfW2Y9V9kD	\N	2026-11-03 19:12:37.130629+00
8	30	fiche_acceptation	30	INSERT	\N	{"source": "odk_auto"}	traitement_auto	collect:jLoIDjqEdWF8j26j	\N	2026-11-03 19:12:52.013598+00
9	31	fiche_acceptation	31	INSERT	\N	{"source": "odk_auto"}	traitement_auto	collect:jLoIDjqEdWF8j26j	\N	2026-11-03 19:13:07.321601+00
\.


--
-- TOC entry 5127 (class 0 OID 69310)
-- Dependencies: 745
-- Data for Name: logistique_chauffeur; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.logistique_chauffeur (chauffeur_id, nom, telephone, email, adresse, numero_permis, categorie_permis, actif, created_at) FROM stdin;
2	Arakaza Dios	79898989	christa@mediabox.bi	Ngagara	4738438	B	t	2026-07-14 17:51:03.969419
1	Ericsson ddhhd	+25768685000	eericsson048@gmail.com	Mutimbuzi; Chaussée d'uvila; kajaga	BDI-3456	B,C	t	2026-07-14 15:38:54.725066
3	Mugisho Cédric	+25776058950	chriscedrickjob@gmail.com	Jabe Q.1	876546789	D	t	2026-07-21 11:21:12.336375
4	MUCO TEST	76206462	test@gmail.com	BWIZA	AABB	C	t	2026-07-23 15:44:50.550192
5	MUCO TEST	76206462	test@gmail.com	BWIZA	AABB	C	t	2026-07-27 10:30:26.634981
6	Kercy celeste Dushime	72345556	dushimekercyceleste@gmail.com	Kabondo	CDE34344	B	t	2026-10-02 16:17:16.913272
\.


--
-- TOC entry 5129 (class 0 OID 69316)
-- Dependencies: 747
-- Data for Name: logistique_vehicule; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.logistique_vehicule (vehicule_id, plaque, marque, modele, consommation_l100, actif, created_at) FROM stdin;
2	D6743A	toyota	hilux	10.00	t	2026-07-14 17:47:34.000552
1	A2345B	Toyota	Hilux	8.00	f	2026-07-14 15:38:00.724785
3	Q3678	Toyota	Crown Royal	60.00	t	2026-07-21 11:06:04.811967
5	MA0030	HYANCE	BUS	3.00	t	2026-07-23 15:52:52.521609
7	B0670A	Toyota	Hilux	10.00	t	2026-10-02 16:16:32.238369
\.


--
-- TOC entry 5131 (class 0 OID 69322)
-- Dependencies: 749
-- Data for Name: mesure_fonctionnement; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.mesure_fonctionnement (fiche_id, debit_descendant_mbps, debit_montant_mbps, latence_ms, consommation_actuelle, quota_abonnement, nombre_personnes_formees, created_at, updated_at) FROM stdin;
29	228.00	64.00	36	3	50	2	2026-11-03 19:12:37.126704+00	2026-11-03 19:12:37.126716+00
30	97.00	31.00	33	4	50	1	2026-11-03 19:12:52.011954+00	2026-11-03 19:12:52.011961+00
31	305.00	53.00	32	3	100	1	2026-11-03 19:13:07.319087+00	2026-11-03 19:13:07.319098+00
\.


--
-- TOC entry 5132 (class 0 OID 69333)
-- Dependencies: 750
-- Data for Name: mission_equipements_transportes; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.mission_equipements_transportes (mission_equipement_id, mission_logistique_id, type_equipement_id, kit_number, quantite) FROM stdin;
1	1	1247	KT-1234	4
5	8	1	IT98759	1
6	8	4		3
7	9	7	001	700
\.


--
-- TOC entry 5134 (class 0 OID 69337)
-- Dependencies: 752
-- Data for Name: mission_logistique; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.mission_logistique (mission_logistique_id, vehicule_id, chauffeur_id, kilometrage_depart, kilometrage_retour, distance_prevue_km, consommation_l100, litres_autorises, date_depart, date_retour, observation, created_at) FROM stdin;
2	2	2	200	200	21	22.00	300.00	2026-07-14 00:00:00	2026-07-15 00:00:00	test mission	2026-07-14 17:55:01.88131
1	1	1	5000	5500	60	83.00	25.00	2026-07-13 00:00:00	2026-07-16 00:00:00	test	2026-07-14 15:40:06.311593
3	2	2	3455	4435	3456	8.00	234.00	2026-07-16 00:00:00	2026-07-23 00:00:00	ert	2026-07-16 14:08:14.90609
8	3	3	5000	5000	150	80.00	70.00	2026-07-21 00:00:00	2026-07-29 00:00:00	Great	2026-07-21 14:40:02.808889
9	5	4	2000	500	100	7.00	50.00	2026-07-29 00:00:00	2026-07-30 00:00:00	TEST	2026-07-23 15:58:47.227606
\.


--
-- TOC entry 5136 (class 0 OID 69344)
-- Dependencies: 754
-- Data for Name: mouvement_stock; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.mouvement_stock (mouvement_stock_id, type_equipement_id, commande_id, type_mouvement_id, stock_avant, quantite_ajoute, stock_apres, date_mouvement, utilisateur_id, observation) FROM stdin;
4	1	\N	2	50	-1	49	2026-07-09 17:39:23.006217	39	Affectation équipement ID 1247 (test). test
5	1	1	1	0	\N	\N	2026-07-14 17:45:47.929216	39	test
6	1	1	1	0	10	\N	2026-07-15 10:17:49.454944	39	test
7	1	1	1	0	5	\N	2026-07-15 11:13:33.384854	39	test
9	2	2	1	0	60	\N	2026-07-17 10:56:32.801106	39	test
10	2	2	1	0	\N	\N	2026-07-17 11:02:53.513229	39	d
11	1	1	1	0	10	\N	2026-07-21 15:50:51.177832	39	test
12	1	1	1	59	20	79	2026-07-21 16:01:10.492835	39	test
13	2	3	1	0	40	40	2026-07-21 16:02:24.813854	39	test
14	4	4	1	0	35	35	2026-07-22 10:08:00.997875	39	test cable com
16	1	\N	2	0	1	\N	2026-07-22 10:12:41.89789	39	Affectation équipement ID 1246 (KIT4M016504324Z2). test
15	4	4	1	35	5	40	2026-07-22 10:08:28.851142	39	test 2
17	1	\N	2	0	1	\N	2026-07-23 10:59:55.624048	39	Affectation équipement ID 1246 (KIT4M016504324Z2). test sorti
18	1	\N	2	0	1	\N	2026-07-23 15:34:50.233936	39	Affectation équipement ID 1245 (KIT401437855JB7). test
19	1	\N	2	0	1	\N	2026-07-23 15:37:16.754098	39	Affectation équipement ID 1244 (KIT4M02841827B4F). test
20	1	\N	2	0	1	\N	2026-07-23 15:46:30.589571	39	Affectation équipement ID 1243 (KIT4M028418462JC). test
21	1	\N	2	79	-1	78	2026-07-23 15:54:51.59669	39	Affectation équipement ID 1242 (KIT4M02841851CRW). test
22	4	\N	2	40	1	41	2026-07-24 14:34:09.099531	39	test
23	4	\N	2	41	1	42	2026-07-24 14:34:09.381734	39	test
24	4	\N	2	42	1	43	2026-07-24 14:34:09.649278	39	test
25	1	\N	2	78	-8	70	2026-07-27 12:05:27.132781	39	Affectation équipements ID [1241, 1239, 1237, 1236, 1234, 1235, 1233, 1231] (KIT4M02841835WPT, KIT4M02841828N8Q, KIT4M028418332XK, KIT4M0284185424M, KIT4M03011466BWX, KIT4M0284183269W, KIT4M02841842VPS, KIT4M030114346WK). test
26	9	6	1	0	200	200	2026-07-31 10:37:25.384794	172	OK
33	4	4	1	43	5	48	2026-08-21 12:45:26.622022	39	teste
34	1	\N	2	70	-2	68	2026-08-21 14:45:47.843581	39	Affectation équipements ID [1238, 1230] (KIT4M02841831PFD, KIT4M03011463FW4). test sortie
35	1	5	1	68	10	78	2026-08-21 15:43:34.410208	39	test
36	1	\N	2	78	-2	76	2026-08-21 15:50:17.852533	39	Affectation équipements ID [1229, 1228] (KIT402775138MP6, KIT40302878896W). test
37	1	8	3	76	34	110	2026-08-26 14:29:04.379286	39	test test
38	1	7	4	110	10	120	2026-08-26 14:36:58.136679	39	test
39	1	\N	10	120	-2	118	2026-08-26 15:32:25.543827	39	Affectation équipements ID [1227, 1226] (KIT402491400NQS, KIT402491401B4W). test test
40	1	\N	9	118	-3	115	2026-08-26 15:50:36.019978	39	Affectation équipements ID [1225, 1222, 1221] (KIT403340953ZDK, KIT401069540, KIT4030287896C8). test test
41	1	\N	12	115	-1	114	2026-08-26 16:07:33.228106	39	Affectation équipement ID 1246 (KIT4M016504324Z2). test
42	1	8	7	114	10	124	2026-08-26 16:37:38.021655	39	test dev
43	1	8	3	124	4	128	2026-08-26 16:40:13.559266	39	\N
44	1	\N	11	128	-2	126	2026-08-26 16:44:19.997804	39	Affectation équipements ID [1214, 1211] (KIT4033409554CP, KIT403340951JK7). ok
45	1	4	3	126	10	136	2026-08-27 09:49:01.082994	21	teste
46	1	7	4	136	10	146	2026-08-27 10:03:08.6244	39	test recue partiel
47	1	1	5	146	100	246	2026-08-27 11:07:18.52646	39	test
48	4	\N	10	48	-10	38	2026-08-27 15:03:45.64607	39	test test (quantité: 10).
49	5	9	3	0	20	20	2026-08-27 15:27:12.289803	39	test test
50	3	10	3	0	20	20	2026-08-27 15:31:08.833098	39	test com
51	5	\N	9	20	-10	10	2026-08-27 15:38:14.527813	39	test (quantité: 10).
52	1	7	4	246	5	251	2026-08-27 16:11:09.753305	39	test
53	4	11	3	38	20	58	2026-08-27 17:21:38.546303	39	test
54	1	12	3	251	20	271	2026-08-27 17:25:50.582839	39	tesst
55	1	12	3	271	10	281	2026-08-27 17:26:07.517082	39	test 2
56	1	13	3	281	20	301	2026-08-28 15:08:40.01112	39	test test
57	1	13	5	301	25	326	2026-08-28 15:11:59.74493	39	test test
58	1	14	3	326	10	336	2026-08-28 15:18:39.114808	39	test test  reception parte...
59	1	15	3	336	40	376	2026-08-28 15:21:55.513967	39	test
60	4	16	7	58	20	78	2026-08-28 15:25:41.712335	39	test
61	4	\N	14	78	-20	58	2026-08-28 15:27:48.54513	39	test test (quantité: 20).
\.


--
-- TOC entry 5138 (class 0 OID 69351)
-- Dependencies: 756
-- Data for Name: photo_acceptation; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.photo_acceptation (photo_id, fiche_id, photo_type_id, uri_fichier, nom_fichier, mime_type, taille_octets, empreinte_sha256, prise_at, latitude, longitude, created_at) FROM stdin;
464	29	345	acceptation/1789468750083_puNjCm8.jpg	1789468750083.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:23.055996+00
465	29	346	acceptation/1789468687187_Gp2dMDi.jpg	1789468687187.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:23.402858+00
466	29	347	acceptation/1789468794642_Bk6o9l5.jpg	1789468794642.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:23.726937+00
467	29	348	acceptation/1789468895396_kewdcr2.jpg	1789468895396.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:24.062333+00
468	29	349	acceptation/1789468956318_sczklI2.jpg	1789468956318.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:24.346875+00
469	29	350	acceptation/1789468988574_cykOkcc.jpg	1789468988574.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:24.622813+00
470	29	351	acceptation/1789469039538_gP0SfAP.jpg	1789469039538.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:24.907039+00
471	29	352	acceptation/1789469085844_IZsmCL5.jpg	1789469085844.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:25.233693+00
472	29	353	acceptation/1789469119505_tS4A2xv.jpg	1789469119505.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:25.515976+00
473	29	354	acceptation/1789469149232_jNGouqV.jpg	1789469149232.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:25.853338+00
474	29	355	acceptation/1789469172683_Pxrr3tL.jpg	1789469172683.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:26.156278+00
475	29	356	acceptation/1789469396536_GJDwjl4.jpg	1789469396536.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:26.49042+00
476	29	357	acceptation/1789469673254_x4hblc5.jpg	1789469673254.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:26.897291+00
477	29	358	acceptation/1789469721899_Nu7aICV.jpg	1789469721899.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:27.185708+00
478	29	359	acceptation/1789469762925_HudMV6J.jpg	1789469762925.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:27.455011+00
479	29	360	acceptation/1789469792521_Z7ggyXS.jpg	1789469792521.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:27.755293+00
480	29	361	acceptation/1789469810983_Gom9Pw0.jpg	1789469810983.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:28.051364+00
481	29	362	acceptation/1789469833091_jdEkCQH.jpg	1789469833091.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:28.324106+00
482	29	363	acceptation/1789469859892_k1LQODP.jpg	1789469859892.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:28.618188+00
483	29	364	acceptation/1789469888707_MySalrC.jpg	1789469888707.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:28.966793+00
484	29	365	acceptation/1789469972926_SF44lsF.jpg	1789469972926.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:29.276563+00
485	29	366	acceptation/1789470017727_ikPtQUB.jpg	1789470017727.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:29.590069+00
486	29	367	acceptation/1789470048809_oCHLW4K.jpg	1789470048809.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:29.883766+00
487	29	368	acceptation/1789470096329_6pbI6rq.jpg	1789470096329.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:30.173918+00
488	29	369	acceptation/1789470229653_oCiRCRD.jpg	1789470229653.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:30.474745+00
489	29	370	acceptation/1789470150792_WQVvSLU.jpg	1789470150792.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:30.76709+00
490	29	371	acceptation/1789470247982_pp3ytzb.jpg	1789470247982.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:31.087094+00
491	29	372	acceptation/1789470210445_4PpvlLF.jpg	1789470210445.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:31.346025+00
492	29	373	acceptation/1789470272829_RndC2KB.jpg	1789470272829.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:31.650234+00
493	29	374	acceptation/1789470291268_7X6oD1U.jpg	1789470291268.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:31.946192+00
494	29	375	acceptation/1789470317369_UO48DIe.jpg	1789470317369.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:32.261195+00
495	29	376	acceptation/1789470448563_VZD9MtD.jpg	1789470448563.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:32.556655+00
496	29	377	acceptation/1789470467442_0VnsyeA.jpg	1789470467442.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:32.970734+00
497	29	378	acceptation/1789470494789_fwpMdhc.jpg	1789470494789.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:33.277403+00
498	29	379	acceptation/1789470509224_KKU5weB.jpg	1789470509224.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:33.713593+00
499	29	380	acceptation/1789470521518_r3Z1OvH.jpg	1789470521518.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:34.00424+00
500	29	381	acceptation/1789470686734_pZmcFsE.jpg	1789470686734.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:34.301423+00
501	29	382	acceptation/1789470727856_xPg0rAl.jpg	1789470727856.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:34.615153+00
502	29	383	acceptation/1789470816782_D0tGRJr.jpg	1789470816782.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:34.935153+00
503	29	384	acceptation/1789471119203_an1HvvX.jpg	1789471119203.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:35.272735+00
504	29	385	acceptation/1789471140587_tt0nR9M.jpg	1789471140587.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:35.567342+00
505	29	386	acceptation/1789472904063_slIsvNr.jpg	1789472904063.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:35.895093+00
506	29	387	acceptation/1789473558844_RykVNk9.jpg	1789473558844.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:36.273225+00
507	30	383	acceptation/1790174295087_kjSs8C7.jpg	1790174295087.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:37.52825+00
508	30	382	acceptation/1790174314565.jpg	1790174314565.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:37.917527+00
509	30	381	acceptation/1790174352438.jpg	1790174352438.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:38.246736+00
510	30	380	acceptation/1790174388724.jpg	1790174388724.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:38.551486+00
511	30	379	acceptation/1790174422946.jpg	1790174422946.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:38.8926+00
512	30	378	acceptation/1790174458705.jpg	1790174458705.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:39.273243+00
513	30	377	acceptation/1790174553279.jpg	1790174553279.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:39.647124+00
514	30	376	acceptation/1790174646927.jpg	1790174646927.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:40.000519+00
515	30	375	acceptation/1790174676772.jpg	1790174676772.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:40.351176+00
516	30	374	acceptation/1790174696946.jpg	1790174696946.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:40.699231+00
517	30	373	acceptation/1790174911073.jpg	1790174911073.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:41.008644+00
518	30	371	acceptation/1790174944476.jpg	1790174944476.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:41.347397+00
519	30	370	acceptation/1790175155782.jpg	1790175155782.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:41.69419+00
520	30	372	acceptation/1790175185360.jpg	1790175185360.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:42.052711+00
521	30	368	acceptation/1790175209179.jpg	1790175209179.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:42.369545+00
522	30	367	acceptation/1790175232878.jpg	1790175232878.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:42.692685+00
523	30	366	acceptation/1790175253614.jpg	1790175253614.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:43.020457+00
524	30	365	acceptation/1790175271478.jpg	1790175271478.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:43.38372+00
525	30	364	acceptation/1790175303206.jpg	1790175303206.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:43.725468+00
526	30	362	acceptation/1790175478986.jpg	1790175478986.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:44.055643+00
527	30	361	acceptation/1790175556829.jpg	1790175556829.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:44.379864+00
528	30	360	acceptation/1790175578446.jpg	1790175578446.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:44.732222+00
529	30	359	acceptation/1790175856167.jpg	1790175856167.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:45.068761+00
530	30	358	acceptation/1790176009911.jpg	1790176009911.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:45.343674+00
531	30	357	acceptation/1790176048143.jpg	1790176048143.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:45.697235+00
532	30	355	acceptation/1790176164196.jpg	1790176164196.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:45.977587+00
533	30	354	acceptation/1790176184373.jpg	1790176184373.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:46.322433+00
534	30	353	acceptation/1790176203481.jpg	1790176203481.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:46.646351+00
535	30	352	acceptation/1790176226113.jpg	1790176226113.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:46.929314+00
536	30	351	acceptation/1790176247233.jpg	1790176247233.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:47.215769+00
537	30	350	acceptation/1790176290199.jpg	1790176290199.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:47.493639+00
538	30	349	acceptation/1790176316601.jpg	1790176316601.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:47.830696+00
539	30	348	acceptation/1790176418331.jpg	1790176418331.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:48.121188+00
540	30	347	acceptation/1790176443308.jpg	1790176443308.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:48.439912+00
541	30	345	acceptation/1790176464652.jpg	1790176464652.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:48.742606+00
542	30	385	acceptation/1790183873402.jpg	1790183873402.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:49.010863+00
543	30	369	acceptation/1790183966389.jpg	1790183966389.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:49.337054+00
544	30	363	acceptation/1790184093512.jpg	1790184093512.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:49.654456+00
545	30	356	acceptation/1790184154386.jpg	1790184154386.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:49.972896+00
546	30	346	acceptation/1790184277266.jpg	1790184277266.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:50.311082+00
547	30	386	acceptation/1790185852057.jpg	1790185852057.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:50.620466+00
548	30	387	acceptation/1790185868833.jpg	1790185868833.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:50.90919+00
549	30	384	acceptation/1790185882327.jpg	1790185882327.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:51.184905+00
550	31	358	acceptation/1789487128983_jZccBE8.jpg	1789487128983.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:52.372461+00
551	31	355	acceptation/1789487232490.jpg	1789487232490.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:52.664282+00
552	31	354	acceptation/1789487255868.jpg	1789487255868.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:53.00287+00
553	31	353	acceptation/1789487284900.jpg	1789487284900.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:53.324096+00
554	31	352	acceptation/1789487314866.jpg	1789487314866.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:53.778634+00
555	31	351	acceptation/1789487356170.jpg	1789487356170.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:54.146059+00
556	31	350	acceptation/1789487388061.jpg	1789487388061.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:54.474535+00
557	31	349	acceptation/1789487417193.jpg	1789487417193.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:54.811113+00
558	31	348	acceptation/1789487488872.jpg	1789487488872.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:55.16722+00
559	31	347	acceptation/1789487853867.jpg	1789487853867.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:55.562861+00
560	31	356	acceptation/1789487991267.jpg	1789487991267.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:55.892797+00
561	31	383	acceptation/1789488258595.jpg	1789488258595.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:56.214021+00
562	31	382	acceptation/1789488353624.jpg	1789488353624.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:56.5336+00
563	31	381	acceptation/1789488388225.jpg	1789488388225.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:56.85739+00
564	31	380	acceptation/1789488472541.jpg	1789488472541.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:57.173872+00
565	31	379	acceptation/1789488563694.jpg	1789488563694.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:57.477947+00
566	31	378	acceptation/1789488590912.jpg	1789488590912.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:57.806489+00
567	31	377	acceptation/1789488614167.jpg	1789488614167.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:58.147539+00
568	31	376	acceptation/1789488633406.jpg	1789488633406.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:58.48056+00
569	31	375	acceptation/1789488653169.jpg	1789488653169.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:58.788193+00
570	31	374	acceptation/1789488674864.jpg	1789488674864.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:59.118056+00
571	31	373	acceptation/1789488698003.jpg	1789488698003.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:59.420361+00
572	31	371	acceptation/1789488720665.jpg	1789488720665.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:12:59.771704+00
573	31	369	acceptation/1789488744595.jpg	1789488744595.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:00.105187+00
574	31	370	acceptation/1789488777968.jpg	1789488777968.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:00.417203+00
575	31	372	acceptation/1789488812892.jpg	1789488812892.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:00.747775+00
576	31	368	acceptation/1789488852437.jpg	1789488852437.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:01.053043+00
577	31	367	acceptation/1789488876318.jpg	1789488876318.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:01.382194+00
578	31	366	acceptation/1789488896765.jpg	1789488896765.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:01.754025+00
579	31	365	acceptation/1789488942828.jpg	1789488942828.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:02.074506+00
580	31	364	acceptation/1789488981070.jpg	1789488981070.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:02.408554+00
581	31	386	acceptation/1789491300542.jpg	1789491300542.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:02.821317+00
582	31	387	acceptation/1789491313900.jpg	1789491313900.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:03.16042+00
583	31	385	acceptation/1789491350998.jpg	1789491350998.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:03.478626+00
584	31	384	acceptation/1789491418968.jpg	1789491418968.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:03.850069+00
585	31	363	acceptation/1789491480487.jpg	1789491480487.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:04.150058+00
586	31	362	acceptation/1789491528253.jpg	1789491528253.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:04.478867+00
587	31	361	acceptation/1789491555748.jpg	1789491555748.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:04.819042+00
588	31	360	acceptation/1789491590863.jpg	1789491590863.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:05.170566+00
589	31	359	acceptation/1789491613692.jpg	1789491613692.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:05.523365+00
590	31	345	acceptation/1789491697908.jpg	1789491697908.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:05.829672+00
591	31	346	acceptation/1789491736024.jpg	1789491736024.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:06.167981+00
592	31	357	acceptation/1789506806547.jpg	1789506806547.jpg	image/jpeg	\N	\N	\N	\N	\N	2026-11-03 19:13:06.490089+00
\.


--
-- TOC entry 5140 (class 0 OID 69364)
-- Dependencies: 758
-- Data for Name: photo_catalogue; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.photo_catalogue (photo_type_id, code_odk, code_section, libelle_section, libelle_photo, description, obligatoire, ordre_affichage, actif, created_at) FROM stdin;
345	photo_batiment_1	photos_generalites	Photos generalites	Photo batiment 1	Type photo créé automatiquement pour le champ ODK photo_batiment_1.	f	1	t	2026-11-03 19:12:22.594523+00
346	photo_plaque_site	photos_generalites	Photos generalites	Photo plaque site	Type photo créé automatiquement pour le champ ODK photo_plaque_site.	f	2	t	2026-11-03 19:12:23.059243+00
347	photo_batiment_2	photos_generalites	Photos generalites	Photo batiment 2	Type photo créé automatiquement pour le champ ODK photo_batiment_2.	f	3	t	2026-11-03 19:12:23.405638+00
348	photo_champ_pv	photos_antenne	Photos antenne	Photo champ pv	Type photo créé automatiquement pour le champ ODK photo_champ_pv.	f	4	t	2026-11-03 19:12:23.729706+00
349	photo_antenne_1	photos_antenne	Photos antenne	Photo antenne 1	Type photo créé automatiquement pour le champ ODK photo_antenne_1.	f	5	t	2026-11-03 19:12:24.065121+00
350	photo_antenne_2	photos_antenne	Photos antenne	Photo antenne 2	Type photo créé automatiquement pour le champ ODK photo_antenne_2.	f	6	t	2026-11-03 19:12:24.349681+00
351	photo_antenne_3	photos_antenne	Photos antenne	Photo antenne 3	Type photo créé automatiquement pour le champ ODK photo_antenne_3.	f	7	t	2026-11-03 19:12:24.625656+00
352	photo_antenne_4	photos_antenne	Photos antenne	Photo antenne 4	Type photo créé automatiquement pour le champ ODK photo_antenne_4.	f	8	t	2026-11-03 19:12:24.909761+00
353	photo_fixation_1	photos_antenne	Photos antenne	Photo fixation 1	Type photo créé automatiquement pour le champ ODK photo_fixation_1.	f	9	t	2026-11-03 19:12:25.236351+00
354	photo_fixation_2	photos_antenne	Photos antenne	Photo fixation 2	Type photo créé automatiquement pour le champ ODK photo_fixation_2.	f	10	t	2026-11-03 19:12:25.518694+00
355	photo_fixation_3	photos_antenne	Photos antenne	Photo fixation 3	Type photo créé automatiquement pour le champ ODK photo_fixation_3.	f	11	t	2026-11-03 19:12:25.856002+00
356	photo_mise_terre	photos_antenne	Photos antenne	Photo mise terre	Type photo créé automatiquement pour le champ ODK photo_mise_terre.	f	12	t	2026-11-03 19:12:26.159061+00
357	photo_plaque_antenne	photos_antenne	Photos antenne	Photo plaque antenne	Type photo créé automatiquement pour le champ ODK photo_plaque_antenne.	f	13	t	2026-11-03 19:12:26.493475+00
358	photo_cables_1	photos_cables	Photos cables	Photo cables 1	Type photo créé automatiquement pour le champ ODK photo_cables_1.	f	14	t	2026-11-03 19:12:26.899978+00
359	photo_cables_2	photos_cables	Photos cables	Photo cables 2	Type photo créé automatiquement pour le champ ODK photo_cables_2.	f	15	t	2026-11-03 19:12:27.188404+00
360	photo_traversee	photos_cables	Photos cables	Photo traversee	Type photo créé automatiquement pour le champ ODK photo_traversee.	f	16	t	2026-11-03 19:12:27.457682+00
361	photo_local_technique	photos_routeur_starlink	Photos routeur starlink	Photo local technique	Type photo créé automatiquement pour le champ ODK photo_local_technique.	f	17	t	2026-11-03 19:12:27.75812+00
362	photo_rsl_1	photos_routeur_starlink	Photos routeur starlink	Photo rsl 1	Type photo créé automatiquement pour le champ ODK photo_rsl_1.	f	18	t	2026-11-03 19:12:28.054142+00
363	photo_rsl_2	photos_routeur_starlink	Photos routeur starlink	Photo rsl 2	Type photo créé automatiquement pour le champ ODK photo_rsl_2.	f	19	t	2026-11-03 19:12:28.327141+00
364	photo_rsl_3	photos_routeur_starlink	Photos routeur starlink	Photo rsl 3	Type photo créé automatiquement pour le champ ODK photo_rsl_3.	f	20	t	2026-11-03 19:12:28.620749+00
365	photo_plaque_rsl	photos_routeur_starlink	Photos routeur starlink	Photo plaque rsl	Type photo créé automatiquement pour le champ ODK photo_plaque_rsl.	f	21	t	2026-11-03 19:12:28.969206+00
366	photo_prise_rsl_1	photos_routeur_starlink	Photos routeur starlink	Photo prise rsl 1	Type photo créé automatiquement pour le champ ODK photo_prise_rsl_1.	f	22	t	2026-11-03 19:12:29.279212+00
367	photo_prise_rsl_2	photos_routeur_starlink	Photos routeur starlink	Photo prise rsl 2	Type photo créé automatiquement pour le champ ODK photo_prise_rsl_2.	f	23	t	2026-11-03 19:12:29.592548+00
368	photo_qos_emplacement	photos_routeur_qos	Photos routeur qos	Photo qos emplacement	Type photo créé automatiquement pour le champ ODK photo_qos_emplacement.	f	24	t	2026-11-03 19:12:29.886278+00
369	photo_qos_3	photos_routeur_qos	Photos routeur qos	Photo qos 3	Type photo créé automatiquement pour le champ ODK photo_qos_3.	f	25	t	2026-11-03 19:12:30.176565+00
370	photo_qos_2	photos_routeur_qos	Photos routeur qos	Photo qos 2	Type photo créé automatiquement pour le champ ODK photo_qos_2.	f	26	t	2026-11-03 19:12:30.477269+00
371	photo_plaque_qos	photos_routeur_qos	Photos routeur qos	Photo plaque qos	Type photo créé automatiquement pour le champ ODK photo_plaque_qos.	f	27	t	2026-11-03 19:12:30.769857+00
372	photo_qos_1	photos_routeur_qos	Photos routeur qos	Photo qos 1	Type photo créé automatiquement pour le champ ODK photo_qos_1.	f	28	t	2026-11-03 19:12:31.089651+00
373	photo_eth_1	photos_routeur_qos	Photos routeur qos	Photo eth 1	Type photo créé automatiquement pour le champ ODK photo_eth_1.	f	29	t	2026-11-03 19:12:31.348728+00
374	photo_eth_2	photos_routeur_qos	Photos routeur qos	Photo eth 2	Type photo créé automatiquement pour le champ ODK photo_eth_2.	f	30	t	2026-11-03 19:12:31.653186+00
375	photo_eth_3	photos_routeur_qos	Photos routeur qos	Photo eth 3	Type photo créé automatiquement pour le champ ODK photo_eth_3.	f	31	t	2026-11-03 19:12:31.948907+00
376	photo_eth_4	photos_routeur_qos	Photos routeur qos	Photo eth 4	Type photo créé automatiquement pour le champ ODK photo_eth_4.	f	32	t	2026-11-03 19:12:32.263868+00
377	photo_prise_qos	photos_routeur_qos	Photos routeur qos	Photo prise qos	Type photo créé automatiquement pour le champ ODK photo_prise_qos.	f	33	t	2026-11-03 19:12:32.559344+00
378	photo_comm_emplacement	photos_community	Photos community	Photo comm emplacement	Type photo créé automatiquement pour le champ ODK photo_comm_emplacement.	f	34	t	2026-11-03 19:12:32.973484+00
379	photo_comm_1	photos_community	Photos community	Photo comm 1	Type photo créé automatiquement pour le champ ODK photo_comm_1.	f	35	t	2026-11-03 19:12:33.28006+00
380	photo_comm_2	photos_community	Photos community	Photo comm 2	Type photo créé automatiquement pour le champ ODK photo_comm_2.	f	36	t	2026-11-03 19:12:33.716449+00
381	photo_comm_3	photos_community	Photos community	Photo comm 3	Type photo créé automatiquement pour le champ ODK photo_comm_3.	f	37	t	2026-11-03 19:12:34.006959+00
382	photo_plaque_comm	photos_community	Photos community	Photo plaque comm	Type photo créé automatiquement pour le champ ODK photo_plaque_comm.	f	38	t	2026-11-03 19:12:34.304103+00
383	photo_prise_comm	photos_community	Photos community	Photo prise comm	Type photo créé automatiquement pour le champ ODK photo_prise_comm.	f	39	t	2026-11-03 19:12:34.617845+00
384	photo_wifi_1	photos_suivi	Photos suivi	Photo wifi 1	Type photo créé automatiquement pour le champ ODK photo_wifi_1.	f	40	t	2026-11-03 19:12:34.937831+00
385	photo_wifi_2	photos_suivi	Photos suivi	Photo wifi 2	Type photo créé automatiquement pour le champ ODK photo_wifi_2.	f	41	t	2026-11-03 19:12:35.274985+00
386	photo_formation_2	photos_suivi	Photos suivi	Photo formation 2	Type photo créé automatiquement pour le champ ODK photo_formation_2.	f	42	t	2026-11-03 19:12:35.570095+00
387	photo_formation_1	photos_suivi	Photos suivi	Photo formation 1	Type photo créé automatiquement pour le champ ODK photo_formation_1.	f	43	t	2026-11-03 19:12:35.89807+00
\.


--
-- TOC entry 5142 (class 0 OID 69373)
-- Dependencies: 760
-- Data for Name: project; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.project (id, client_id, bailleur_id, code, name, description, statut_id, start_date, end_date, target_sites, target_starlink_kits, target_qos_routers, budget_amount, budget_currency, created_at, updated_at) FROM stdin;
2	134	3	001	PROJET ISP	OK	3	2026-07-27	2026-07-27	5	5	1	100000.00	3	2026-07-29 09:34:18.254534	2026-07-29 09:34:18.254547
3	339	1	PRJ-2026-MBX	Mediabox Nyakiriza	Élargir l'accès aux services énergétiques pour les ménages, les entreprises, les écoles et les centres de santé dans les zones rurales du Burundi.	2	2026-11-03	2027-11-29	411	411	411	100000.00	2	2026-11-04 10:54:38.058444	2026-11-04 10:54:38.058461
\.


--
-- TOC entry 5144 (class 0 OID 69385)
-- Dependencies: 762
-- Data for Name: province; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.province (province_id, code_odk, nom, actif, created_at, updated_at) FROM stdin;
1	p_bubanza_982b3a	BUBANZA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
2	p_bujumbura_e7ce4c	BUJUMBURA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
3	p_bururi_24dc57	BURURI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
4	p_cankuzo_383ac7	CANKUZO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
5	p_cibitoke_5e6328	CIBITOKE	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
6	p_gitega_2fc64a	GITEGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
7	p_karuzi_52d5e2	KARUZI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
8	p_kayanza_8690f5	KAYANZA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
9	p_kirundo_15097a	KIRUNDO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
10	p_makamba_5037c0	MAKAMBA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
11	p_muyinga_9dc7f5	MUYINGA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
12	p_mwaro_7e73ca	MWARO	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
13	p_ngozi_2f2987	NGOZI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
14	p_rumonge_544fe5	RUMONGE	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
15	p_rutana_7bab66	RUTANA	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
16	p_ruyigi_388691	RUYIGI	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
\.


--
-- TOC entry 5146 (class 0 OID 69393)
-- Dependencies: 764
-- Data for Name: ref_conformite; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.ref_conformite (code, libelle, ordre_affichage, actif) FROM stdin;
c	Conforme	1	t
nc	Non conforme	2	t
na	Non applicable	3	t
\.


--
-- TOC entry 5147 (class 0 OID 69398)
-- Dependencies: 765
-- Data for Name: ref_decision_acceptation; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.ref_decision_acceptation (code, libelle, ordre_affichage, actif) FROM stdin;
acceptee	Installation acceptée sans réserve	1	t
avec_reserves	Installation acceptée avec réserves	2	t
refusee	Installation non acceptée	3	t
\.


--
-- TOC entry 5148 (class 0 OID 69403)
-- Dependencies: 766
-- Data for Name: signature_acceptation; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.signature_acceptation (signature_id, fiche_id, signature_type_id, uri_fichier, empreinte_sha256, signe_par, signe_at, created_at) FROM stdin;
10	29	6	signature_acceptation/1789471244609.jpg	\N	irambona_brillant_divin	2026-09-15 10:00:16+00	2026-11-03 19:12:36.546424+00
11	29	5	signature_acceptation/1789473465173.jpg	\N	BIGIRINDAVYI AMEDEE	2026-09-15 10:00:16+00	2026-11-03 19:12:36.820542+00
12	29	7	signature_acceptation/1789473492836.jpg	\N	BIGIRINDAVYI AMEDEE	2026-09-15 10:00:16+00	2026-11-03 19:12:37.125668+00
13	30	7	signature_acceptation/1790183613085.jpg	\N	Bigirindavyi Amédée	2026-09-23 15:54:28+00	2026-11-03 19:12:51.460731+00
14	30	6	signature_acceptation/1790183635342.jpg	\N	iradukunda_beni_frey	2026-09-23 15:54:28+00	2026-11-03 19:12:51.755229+00
15	30	5	signature_acceptation/1790183670523.jpg	\N	Bigirindavyi Amédée	2026-09-23 15:54:28+00	2026-11-03 19:12:52.01115+00
16	31	5	signature_acceptation/1789491128900.jpg	\N	Arakaza Richard	2026-09-15 19:54:09+00	2026-11-03 19:13:06.779056+00
17	31	6	signature_acceptation/1789491141977.jpg	\N	iradukunda_beni_frey	2026-09-15 19:54:09+00	2026-11-03 19:13:07.074453+00
18	31	7	signature_acceptation/1789491190370.jpg	\N	Arakaza Richard	2026-09-15 19:54:09+00	2026-11-03 19:13:07.31829+00
\.


--
-- TOC entry 5150 (class 0 OID 69414)
-- Dependencies: 768
-- Data for Name: signature_catalogue; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.signature_catalogue (signature_type_id, code_odk, libelle, ordre_affichage, actif) FROM stdin;
5	signature_representant_site	Signature du représentant du site	1	t
6	signature_installateur	Signature de l’installateur	2	t
7	signature_controleur	Signature du contrôleur / réceptionnaire	3	t
\.


--
-- TOC entry 5152 (class 0 OID 69419)
-- Dependencies: 770
-- Data for Name: site; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.site (site_id, commune_id, code_odk, nom, type_site, latitude_ref, longitude_ref, actif, created_at, updated_at) FROM stdin;
1	1	s_bubanza_bds_bubanza_bubanza_buvyuko_effd79	BUVYUKO	FOSA	-3.059530	29.347300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
2	1	s_bubanza_bds_bubanza_bubanza_cds_ngara_421dbb	CDS NGARA	FOSA	-3.017409	29.349297	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
3	1	s_bubanza_bds_bubanza_bubanza_gitanga_58a029	GITANGA	FOSA	-2.980940	29.361680	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
4	1	s_bubanza_bds_bubanza_bubanza_zina_54db5e	ZINA	FOSA	-3.041200	29.313070	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
5	2	s_bubanza_bds_bubanza_musigati_buhurika_d7a165	BUHURIKA	FOSA	-3.087730	29.393080	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
6	2	s_bubanza_bds_bubanza_musigati_rugeyo_2bfb56	RUGEYO	FOSA	-2.574150	29.282390	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
7	2	s_bubanza_bds_bubanza_musigati_rushiha_41c446	RUSHIHA	FOSA	-2.574650	29.272290	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
8	3	s_bubanza_bds_mpanda_gihanga_amahoro_de__29b65e	AMAHORO DE KAGWEMA	FOSA	-3.157090	29.280460	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
9	4	s_bubanza_bds_mpanda_mpanda_butanuka_f18ef5	BUTANUKA	FOSA	-3.143180	29.434660	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
10	4	s_bubanza_bds_mpanda_mpanda_murengeza_98c54a	MURENGEZA	FOSA	-3.203271	29.373272	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
11	5	s_bubanza_bds_mpanda_rugazi_kirengane_ff6809	KIRENGANE	FOSA	-3.205121	29.433081	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
12	5	s_bubanza_bds_mpanda_rugazi_ruce_3c2381	RUCE	FOSA	-3.170180	29.502460	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
13	6	s_bubanza_bubanza_bubanza_cimbizi_e5a088	CIMBIZI	ECOFO	-3.081300	29.317600	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
14	7	s_bubanza_gihanga_gihanga_kagwema_ii_92a623	KAGWEMA II	ECOFO	-3.144722	29.276389	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
15	8	s_bubanza_musigati_musigati_rugeyo_2efc72	RUGEYO	ECOFO	2.950153	29.456946	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
16	9	s_bubanza_rugazi_rugazi_kirengane_741577	KIRENGANE	ECOFO	3.214622	29.446169	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
17	9	s_bubanza_rugazi_rugazi_mabuye_09b26c	MABUYE	ECOFO	3.213468	29.419628	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
18	9	s_bubanza_rugazi_rugazi_manege_6be5d7	MANEGE	ECOFO	3.245947	29.424667	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
19	9	s_bubanza_rugazi_rugazi_nyagatobe_i_d0ab0f	NYAGATOBE I	ECOFO	3.242523	29.436363	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
20	9	s_bubanza_rugazi_rugazi_nyunzwe_893ec7	NYUNZWE	ECOFO	3.114916	29.140272	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
21	10	s_bujumbura_bds_isare_isare_gahabwa_8e2072	GAHABWA	FOSA	-3.351800	29.412300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
22	10	s_bujumbura_bds_isare_isare_hc_muberure_512432	HC MUBERURE	FOSA	-3.321600	29.443500	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
23	10	s_bujumbura_bds_isare_isare_ruhinga_a30ca4	RUHINGA	FOSA	\N	29.525300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
24	11	s_bujumbura_bds_isare_mubimbi_matyazo_bb429d	MATYAZO	FOSA	-3.315800	29.489500	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
25	12	s_bujumbura_bds_isare_mutimbuzi_kirekura_640ce4	KIREKURA	FOSA	-3.264300	29.417000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
26	12	s_bujumbura_bds_isare_mutimbuzi_rukaramu_caaaa7	RUKARAMU	FOSA	-3.305200	29.311400	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
27	13	s_bujumbura_bds_kabezi_kabezi_kimina_320966	KIMINA	FOSA	-3.498400	29.369300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
28	13	s_bujumbura_bds_kabezi_kabezi_mutumba_hc_75f7e4	MUTUMBA - HC	FOSA	-3.588400	29.361000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
29	14	s_bujumbura_bds_kabezi_mutambu_burima_df7327	BURIMA	FOSA	-3.488900	29.408400	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
30	14	s_bujumbura_bds_kabezi_mutambu_mukonko_6bec5f	MUKONKO	FOSA	-3.528790	29.425000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
31	15	s_bujumbura_bds_rwibaga_mugongo_manga_ka_43ad4d	KANKIMA	FOSA	-3.442800	29.485000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
32	16	s_bujumbura_bds_rwibaga_nyabiraba_nyabib_61f0c7	NYABIBONDO	FOSA	-3.442800	29.485000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
33	17	s_bururi_bds_bururi_bururi_bamba_97bdd4	BAMBA	FOSA	-3.940150	29.761630	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
34	17	s_bururi_bds_bururi_bururi_gahago_90f7b6	GAHAGO	FOSA	-4.064116	29.682456	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
35	17	s_bururi_bds_bururi_bururi_kajabure_5dc0ac	KAJABURE	FOSA	-4.103830	29.606570	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
36	17	s_bururi_bds_bururi_bururi_mubuga_3dfe44	MUBUGA	FOSA	-3.885526	29.587054	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
37	17	s_bururi_bds_bururi_bururi_ndagano_5c3cd7	NDAGANO	FOSA	-4.012170	29.672588	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
38	17	s_bururi_bds_bururi_bururi_nyagatovu_b7f76b	NYAGATOVU	FOSA	-3.958091	29.746759	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
39	17	s_bururi_bds_bururi_bururi_nyantobo_b1eea2	NYANTOBO	FOSA	-3.996460	29.607650	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
40	17	s_bururi_bds_bururi_bururi_nyavyamo_b329d1	NYAVYAMO	FOSA	-3.910510	29.697350	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
41	18	s_bururi_bds_bururi_vyanda_bugeni_3e4de2	BUGENI	FOSA	-4.068090	29.642850	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
42	18	s_bururi_bds_bururi_vyanda_gitsiro_17cc89	GITSIRO	FOSA	-4.015260	29.570490	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
43	18	s_bururi_bds_bururi_vyanda_rweza_b5e37e	RWEZA	FOSA	-4.103860	29.606390	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
44	19	s_bururi_bds_matana_matana_bihanga_64fcf4	BIHANGA	FOSA	-3.767871	29.683384	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
45	19	s_bururi_bds_matana_matana_nyagihotora_842df9	NYAGIHOTORA	FOSA	-3.722230	29.737940	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
46	19	s_bururi_bds_matana_matana_ruzira_97408a	RUZIRA	FOSA	-2.701025	29.101445	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
47	20	s_bururi_bds_matana_mugamaba_kibezi_d2a9e8	KIBEZI	FOSA	-3.699748	29.517019	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
48	21	s_bururi_bds_rutovu_rutovu_bigomogomo_aba915	BIGOMOGOMO	FOSA	-3.852380	29.918580	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
49	21	s_bururi_bds_rutovu_rutovu_condi_1957f7	CONDI	FOSA	-3.795310	29.845735	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
50	21	s_bururi_bds_rutovu_rutovu_kivubo_78c62f	KIVUBO	FOSA	-3.814310	29.879690	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
51	21	s_bururi_bds_rutovu_rutovu_muhweza_944dda	MUHWEZA	FOSA	-3.982990	29.834800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
52	21	s_bururi_bds_rutovu_rutovu_ruhando_59cdb0	RUHANDO	FOSA	-3.895180	29.973870	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
53	22	s_bururi_bds_rutovu_songa_horezo_a14e64	HOREZO	FOSA	-3.850070	29.578110	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
54	22	s_bururi_bds_rutovu_songa_kiruri_a218f6	KIRURI	FOSA	-3.709130	29.493540	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
55	22	s_bururi_bds_rutovu_songa_muheka_6626cc	MUHEKA	FOSA	-3.873330	29.589810	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
56	22	s_bururi_bds_rutovu_songa_ndago_9bf4d5	NDAGO	FOSA	-3.816020	29.544660	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
57	23	s_cankuzo_bds_cankuzo_cankuzo_gatungurwe_421d92	GATUNGURWE	FOSA	-3.175000	30.605556	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
58	23	s_cankuzo_bds_cankuzo_cankuzo_minyare_e72c70	MINYARE	FOSA	-3.217640	30.492760	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
59	23	s_cankuzo_bds_cankuzo_cankuzo_musenyi_78ce8c	MUSENYI	FOSA	-3.214960	30.612900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
60	24	s_cankuzo_bds_cankuzo_cendajuru_cendajur_122676	CENDAJURU	FOSA	-3.303220	30.587510	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
61	24	s_cankuzo_bds_cankuzo_cendajuru_gashigwe_8ba2b3	GASHIGWE	FOSA	-3.367580	30.581920	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
62	24	s_cankuzo_bds_cankuzo_cendajuru_misugi_ebf525	MISUGI	FOSA	-3.279510	30.756720	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
63	24	s_cankuzo_bds_cankuzo_cendajuru_nyamugar_928772	NYAMUGARI	FOSA	-3.331944	30.555278	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
64	25	s_cankuzo_bds_cankuzo_kigamba_gitanga_2d6edb	GITANGA	FOSA	-2.997778	30.618889	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
65	25	s_cankuzo_bds_cankuzo_kigamba_humure_7833c1	HUMURE	FOSA	-3.110920	30.586060	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
66	25	s_cankuzo_bds_cankuzo_kigamba_rujungu_a408e5	RUJUNGU	FOSA	-2.928611	30.578889	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
67	25	s_cankuzo_bds_cankuzo_kigamba_shinge_05babb	SHINGE	FOSA	-2.970750	30.567530	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
68	26	s_cankuzo_bds_murore_gisagara_gitwenge_86ae4b	GITWENGE	FOSA	-3.195950	30.707080	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
69	26	s_cankuzo_bds_murore_gisagara_murago_bf7d7e	MURAGO	FOSA	-3.256667	30.693611	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
70	26	s_cankuzo_bds_murore_gisagara_rusigabang_79bddb	RUSIGABANGAZI	FOSA	-3.245000	30.779167	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
71	27	s_cankuzo_bds_murore_mishiha_gishungo_a44f8d	GISHUNGO	FOSA	-3.069130	30.679320	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
72	27	s_cankuzo_bds_murore_mishiha_rusagamba_c680e5	RUSAGAMBA	FOSA	-3.060630	30.675160	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
73	28	s_cibitoke_bds_bukinanyana_bukinanyana_c_d0ae8e	CDS KABERE	FOSA	-2.843580	29.284060	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
74	28	s_cibitoke_bds_bukinanyana_bukinanyana_g_0ec442	GAHABURA	FOSA	-2.887880	29.294920	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
75	28	s_cibitoke_bds_bukinanyana_bukinanyana_k_d867ef	KIRUHURA	FOSA	-2.874530	29.389340	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
76	29	s_cibitoke_bds_bukinanyana_murwi_buhayir_2370d4	BUHAYIRA	FOSA	-2.708910	29.282900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
77	29	s_cibitoke_bds_bukinanyana_murwi_buhindo_931d9a	BUHINDO	FOSA	-2.841670	29.197390	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
78	29	s_cibitoke_bds_bukinanyana_murwi_butega_e098f3	BUTEGA	FOSA	-2.704940	29.055770	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
79	29	s_cibitoke_bds_bukinanyana_murwi_buziras_dd529d	BUZIRASAZI	FOSA	-2.961180	29.333300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
80	30	s_cibitoke_bds_mabayi_mabayi_cds_busesa_7a8415	CDS BUSESA	FOSA	-2.717990	29.170258	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
81	30	s_cibitoke_bds_mabayi_mabayi_kibande_bf0b2d	KIBANDE	FOSA	-2.715390	29.244970	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
82	30	s_cibitoke_bds_mabayi_mabayi_miremera_262783	MIREMERA	FOSA	-2.638370	29.196280	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
83	30	s_cibitoke_bds_mabayi_mabayi_muhungu_87b4f5	MUHUNGU	FOSA	-2.780160	29.251640	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
84	31	s_cibitoke_bds_mabayi_mugina_camakombe_49203b	CAMAKOMBE	FOSA	-2.704940	29.055770	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
85	31	s_cibitoke_bds_mabayi_mugina_gifunzo_74bd1e	GIFUNZO	FOSA	-2.658800	29.127520	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
86	31	s_cibitoke_bds_mabayi_mugina_hc_ruziba_8ff84a	HC RUZIBA	FOSA	-2.701350	29.101420	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
87	31	s_cibitoke_bds_mabayi_mugina_kagurutsi_437b2b	KAGURUTSI	FOSA	-2.627010	29.137270	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
88	31	s_cibitoke_bds_mabayi_mugina_nyamakarabo_d4262e	NYAMAKARABO	FOSA	-2.657110	29.088520	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
89	31	s_cibitoke_bds_mabayi_mugina_rubona_ffec14	RUBONA	FOSA	-2.679770	29.165020	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
90	32	s_cibitoke_buganda_buganda_mbubi_badbb5	MBUBI	ECOFO	2.953367	29.219593	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
91	32	s_cibitoke_buganda_buganda_murambi_cc61fc	MURAMBI	ECOFO	2.917429	29.151118	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
92	32	s_cibitoke_buganda_buganda_ruhagarika_8f5737	RUHAGARIKA	ECOFO	2.922465	29.173413	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
93	33	s_cibitoke_bukinanyana_bukinanyana_bugar_f3406f	BUGARAMA	ECOFO	-2.936389	29.456389	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
94	33	s_cibitoke_bukinanyana_bukinanyana_jabwe_327c2f	JABWE	ECOFO	-2.842222	29.278611	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
95	33	s_cibitoke_bukinanyana_bukinanyana_runeg_792694	RUNEGE	ECOFO	-3.129738	29.431979	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
96	34	s_gitega_bds_gitega_gasorwe_pss_mutobo_a2c1c5	PSS MUTOBO	FOSA	-3.373545	29.906380	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
97	35	s_gitega_bds_gitega_giheta_bukinga_27af90	BUKINGA	FOSA	-3.297670	29.874780	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
98	35	s_gitega_bds_gitega_giheta_gasunu_61cb27	GASUNU	FOSA	-3.359200	29.972940	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
99	35	s_gitega_bds_gitega_giheta_muremera_07ce4b	MUREMERA	FOSA	-3.343860	29.910530	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
100	35	s_gitega_bds_gitega_giheta_pss_kiriba_392b21	PSS KIRIBA	FOSA	-3.350398	29.957473	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
101	36	s_gitega_bds_gitega_gitega_cds_mukanda_74e10e	CDS MUKANDA	FOSA	-3.295670	30.153690	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
102	36	s_gitega_bds_gitega_gitega_ceru_b0d11c	CERU	FOSA	-3.441340	29.958330	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
103	37	s_gitega_bds_gitega_giteranyi_rubamvyi_8103a2	RUBAMVYI	FOSA	-3.488038	29.997409	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
104	38	s_gitega_bds_kibuye_bukirasazi_cds_bukwa_1468d9	CDS BUKWAVU	FOSA	-3.701333	29.965043	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
105	38	s_gitega_bds_kibuye_bukirasazi_cds_bunyu_5d1385	CDS BUNYUKA	FOSA	-3.735160	29.942400	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
106	38	s_gitega_bds_kibuye_bukirasazi_cds_rukok_503ccb	CDS RUKOKI	FOSA	-3.730520	29.993640	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
107	39	s_gitega_bds_kibuye_buraza_cds_buraza_8f5ea2	CDS BURAZA	FOSA	-3.746220	29.902760	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
108	39	s_gitega_bds_kibuye_buraza_cds_buriza_e00879	CDS BURIZA	FOSA	-3.784350	29.881700	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
109	39	s_gitega_bds_kibuye_buraza_cds_nyarunazi_bcf03f	CDS NYARUNAZI	FOSA	-3.785330	29.958900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
110	40	s_gitega_bds_kibuye_itaba_cds_buhoro_95ba77	CDS BUHORO	FOSA	-3.517910	30.049580	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
111	40	s_gitega_bds_kibuye_itaba_cds_gisikara_803a00	CDS GISIKARA	FOSA	-3.666610	30.045660	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
112	40	s_gitega_bds_kibuye_itaba_cds_ruhanza_774b91	CDS RUHANZA	FOSA	-3.609559	30.020320	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
113	41	s_gitega_bds_kibuye_makebuko_cds_karoba_de3485	CDS KAROBA	FOSA	-3.513040	29.928470	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
114	41	s_gitega_bds_kibuye_makebuko_cds_murenda_1061e7	CDS MURENDA	FOSA	-3.601710	29.949800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
115	42	s_gitega_bds_mutaho_bugendana_cds_busang_087005	CDS BUSANGANA	FOSA	-3.258250	29.829650	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
116	42	s_gitega_bds_mutaho_bugendana_cds_nyaker_1ea5cd	CDS NYAKERU	FOSA	-3.237760	29.923630	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
117	43	s_gitega_bds_mutaho_mutaho_cds_nyamagana_f29cd8	CDS NYAMAGANA	FOSA	-3.181385	29.871978	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
118	43	s_gitega_bds_mutaho_mutaho_cds_nzove_3592ca	CDS NZOVE	FOSA	-3.099780	29.844800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
119	44	s_gitega_bds_ryasoro_gishubi_mugaruro_9e2879	MUGARURO	FOSA	-3.590940	29.907860	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
120	44	s_gitega_bds_ryasoro_gishubi_nyabitanga_1d9a9f	NYABITANGA	FOSA	-3.657750	29.902870	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
121	44	s_gitega_bds_ryasoro_gishubi_rurimbi_2f337c	RURIMBI	FOSA	-3.644950	29.907000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
122	45	s_gitega_bds_ryasoro_nyarusange_biziya_d18a3b	BIZIYA	FOSA	-3.556180	29.786510	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
123	45	s_gitega_bds_ryasoro_nyarusange_bukoro_d0374d	BUKORO	FOSA	-3.545580	29.868980	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
124	45	s_gitega_bds_ryasoro_nyarusange_murambi_ee96ee	MURAMBI	FOSA	-3.618959	29.829504	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
125	46	s_gitega_bds_ryasoro_ryansoro_mpunge_573b8d	MPUNGE	FOSA	-3.648020	29.776730	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
126	46	s_gitega_bds_ryasoro_ryansoro_nyakarambo_2de5c8	NYAKARAMBO	FOSA	-3.685885	29.843715	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
127	46	s_gitega_bds_ryasoro_ryansoro_ryansoro_16ca2d	RYANSORO	FOSA	-3.712510	29.792300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
128	47	s_gitega_bugendana_bugendana_kivuvu_ii_5f3513	KIVUVU II	ECOFO	-3.257700	29.987600	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
129	48	s_gitega_nyarusange_nyarusange_bukoroii_398bbd	BUKOROII	ECOFO	-3.540990	29.867167	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
130	48	s_gitega_nyarusange_nyarusange_gatwaro_d9d843	GATWARO	ECOFO	-3.618468	29.811021	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
131	49	s_gitega_ryansoro_ryansoro_mahonda_45bcbf	MAHONDA	ECOFO	-3.669150	29.849444	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
132	50	s_karuzi_bds_buhiga_bugenyuzi_cds_bihemb_8e458d	CDS BIHEMBA	FOSA	-3.092600	30.025900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
133	50	s_karuzi_bds_buhiga_bugenyuzi_cds_buhind_944d19	CDS BUHINDYE	FOSA	-3.039700	30.017800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
134	50	s_karuzi_bds_buhiga_bugenyuzi_cds_kirand_f44f25	CDS KIRANDA	FOSA	-3.056400	30.121300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
135	50	s_karuzi_bds_buhiga_bugenyuzi_cds_masabo_8d5e69	CDS MASABO	FOSA	-3.149300	30.074300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
136	50	s_karuzi_bds_buhiga_bugenyuzi_cds_rugazi_4cdd9b	CDS RUGAZI	FOSA	-3.017600	30.045000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
137	51	s_karuzi_bds_buhiga_buhiga_cds_kanyange_2f79b4	CDS KANYANGE	FOSA	-3.118500	30.224300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
138	51	s_karuzi_bds_buhiga_buhiga_cds_rudaraza_811c1e	CDS RUDARAZA	FOSA	-3.066200	30.210500	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
139	51	s_karuzi_bds_buhiga_buhiga_cds_rukamba_6fabac	CDS RUKAMBA	FOSA	-3.157100	30.109300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
140	51	s_karuzi_bds_buhiga_buhiga_cds_rutongani_7ed1ca	CDS RUTONGANIKWA	FOSA	-3.012900	30.239100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
141	52	s_karuzi_bds_buhiga_gitaramuka_cds_ntund_6a4ab8	CDS NTUNDA	FOSA	-2.992600	30.123600	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
142	52	s_karuzi_bds_buhiga_gitaramuka_cds_nyaka_d02c8e	CDS NYAKABUGU	FOSA	-3.038800	30.109300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
143	53	s_karuzi_bds_nyabikere_gihogazi_kivoga_cbbed6	KIVOGA	FOSA	-3.152300	29.939900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
144	53	s_karuzi_bds_nyabikere_gihogazi_mugogo_e2b587	MUGOGO	FOSA	-3.070080	29.965100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
145	53	s_karuzi_bds_nyabikere_gihogazi_ruganira_855328	RUGANIRA	FOSA	-3.156000	29.905600	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
146	53	s_karuzi_bds_nyabikere_gihogazi_rusamaza_23c04e	RUSAMAZA	FOSA	-3.172400	30.018700	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
147	54	s_karuzi_bds_nyabikere_mutumba_gasera_60a452	GASERA	FOSA	-3.159300	30.206200	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
148	54	s_karuzi_bds_nyabikere_mutumba_gisimbawa_e93e81	GISIMBAWAGA	FOSA	-3.178400	30.220200	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
149	54	s_karuzi_bds_nyabikere_mutumba_kibuye_947afe	KIBUYE	FOSA	-3.148100	30.240000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
150	54	s_karuzi_bds_nyabikere_mutumba_sagara_4a3db9	SAGARA	FOSA	-3.235900	30.229000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
151	55	s_karuzi_bds_nyabikere_nyabikere_mazita_7ad447	MAZITA	FOSA	-3.211300	30.168100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
152	55	s_karuzi_bds_nyabikere_nyabikere_nyaruna_ca1b1a	NYARUNAZI	FOSA	-3.305500	30.145300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
153	55	s_karuzi_bds_nyabikere_nyabikere_rugwiza_0dddf1	RUGWIZA	FOSA	-3.205000	30.134200	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
154	56	s_karuzi_bds_nyabikere_shombo_gikombe_87335a	GIKOMBE	FOSA	-3.245500	30.087200	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
155	56	s_karuzi_bds_nyabikere_shombo_nyarurambi_470a72	NYARURAMBI	FOSA	-3.335900	30.071700	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
156	57	s_kayanza_bds_gahombo_gahombo_shurugumya_232fb3	SHURUGUMYA	FOSA	-3.204210	29.707250	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
157	58	s_kayanza_bds_gahombo_gatara_kanyankuru_060deb	KANYANKURU	FOSA	-2.980212	29.556042	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
158	58	s_kayanza_bds_gahombo_gatara_kibaribari_c34efd	KIBARIBARI	FOSA	-2.977070	29.683930	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
159	59	s_kayanza_bds_kayanza_gashoho_mugoyi_de3299	MUGOYI	FOSA	-2.863724	29.577392	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
160	59	s_kayanza_bds_kayanza_gashoho_musonge_ea11ea	MUSONGE	FOSA	-3.040147	29.639146	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
161	60	s_kayanza_bds_kayanza_kabarore_manga_d52cfd	MANGA	FOSA	-2.811490	29.648900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
162	60	s_kayanza_bds_kayanza_kabarore_rugazi_536be7	RUGAZI	FOSA	-2.843480	29.490610	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
163	60	s_kayanza_bds_kayanza_kabarore_ryamukona_9c63a8	RYAMUKONA	FOSA	-2.810590	29.695430	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
164	61	s_kayanza_bds_musema_giteranyi_munyinya_375adf	MUNYINYA	FOSA	-3.141453	29.662826	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
165	62	s_kayanza_bds_musema_matongo_murambi_70616d	MURAMBI	FOSA	-3.137920	29.621800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
166	63	s_kayanza_bds_musema_rango_busoro_fc7050	BUSORO	FOSA	-3.204180	29.707230	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
167	63	s_kayanza_bds_musema_rango_gihororo_af0cb5	GIHORORO	FOSA	-3.080320	29.816960	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
168	63	s_kayanza_bds_musema_rango_gikomero_42c8c3	GIKOMERO	FOSA	-3.145980	29.825280	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
169	63	s_kayanza_bds_musema_rango_nyabitwe_66f7ec	NYABITWE	FOSA	-3.209460	29.742060	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
170	64	s_kirundo_ntega_ntega_kanabugiri_ce0714	KANABUGIRI	ECOFO	-2.620619	30.027600	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
171	65	s_makamba_bds_makamba_kayogoro_cds_dunga_8231a8	CDS DUNGA	FOSA	-4.176300	29.930200	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
172	65	s_makamba_bds_makamba_kayogoro_cds_mayan_340cda	CDS MAYANGE	FOSA	-4.251500	30.008800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
173	65	s_makamba_bds_makamba_kayogoro_cds_muham_8eacfb	CDS MUHAMA	FOSA	-4.189500	29.961200	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
231	79	s_muyinga_gashoho_gashoho_buvumbi_365d9b	BUVUMBI	ECOFO	-2.705000	30.248000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
174	65	s_makamba_bds_makamba_kayogoro_cds_nyant_665c85	CDS NYANTAKARA	FOSA	-4.182000	30.013000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
175	65	s_makamba_bds_makamba_kayogoro_hc_mugeni_95f1da	HC MUGENI	FOSA	-4.117500	30.055400	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
176	66	s_makamba_bds_makamba_kibago_bukeye_i_c627ea	BUKEYE I	FOSA	-4.298700	29.912500	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
177	66	s_makamba_bds_makamba_kibago_cds_kivoga_677946	CDS KIVOGA	FOSA	-4.316400	29.869100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
178	66	s_makamba_bds_makamba_kibago_cds_kiyange_9bb56b	CDS KIYANGE	FOSA	-4.214800	29.916800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
179	66	s_makamba_bds_makamba_kibago_migongo_353761	MIGONGO	FOSA	-4.210100	29.880200	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
180	66	s_makamba_bds_makamba_kibago_ps_jimbi_2d2179	PS JIMBI	FOSA	-4.273500	29.851200	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
181	67	s_makamba_bds_makamba_makamba_cds_canda_09df20	CDS CANDA	FOSA	-4.200300	29.851400	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
182	67	s_makamba_bds_makamba_makamba_cds_giseny_3bbdd4	CDS GISENYI	FOSA	-4.166300	29.781300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
183	67	s_makamba_bds_makamba_makamba_cds_muresi_ae1cb2	CDS MURESI	FOSA	-4.114300	29.780400	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
184	68	s_makamba_bds_nyanza_lac_mabanda_cds_git_e37c13	CDS GITARA	FOSA	-4.350100	29.792800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
185	68	s_makamba_bds_nyanza_lac_mabanda_cds_mus_ed1658	CDS MUSENYI	FOSA	-4.361200	29.767700	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
186	69	s_makamba_bds_nyanza_lac_nyanza_lac_cds__f5e025	CDS NYABUTARE	FOSA	-4.318500	29.644000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
187	69	s_makamba_bds_nyanza_lac_nyanza_lac_cds__53572b	CDS RUVUMERA	FOSA	-4.259000	29.655700	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
188	70	s_makamba_bds_nyanza_lac_vugizo_cds_giku_6fa404	CDS GIKUZI	FOSA	-4.136900	29.711700	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
189	70	s_makamba_bds_nyanza_lac_vugizo_cds_gish_4d50ec	CDS GISHIHA	FOSA	-4.107400	29.711600	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
190	71	s_muyinga_bds_gashoho_gashoho_cds_bonero_c7d363	CDS BONERO	FOSA	-2.759300	30.199500	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
191	71	s_muyinga_bds_gashoho_gashoho_cds_gisaba_f890f2	CDS GISABAZUBA	FOSA	-2.763200	30.132400	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
192	71	s_muyinga_bds_gashoho_gashoho_cds_mirwa_e70dd2	CDS MIRWA	FOSA	-2.680700	30.250600	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
193	71	s_muyinga_bds_gashoho_gashoho_cds_musama_642b9b	CDS MUSAMA	FOSA	-2.707400	30.224700	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
194	71	s_muyinga_bds_gashoho_gashoho_hc_nyagato_76d45e	HC NYAGATOVU	FOSA	-2.749900	30.177100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
195	72	s_muyinga_bds_gashoho_gasorwe_cds_buzibi_24d2f1	CDS BUZIBIRA	FOSA	-2.822100	30.304500	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
196	72	s_muyinga_bds_gashoho_gasorwe_cds_karama_354dd0	CDS KARAMA	FOSA	-2.799700	30.223900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
197	72	s_muyinga_bds_gashoho_gasorwe_cds_nyungu_f1fe86	CDS NYUNGU	FOSA	-2.812100	30.248300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
198	73	s_muyinga_bds_giteranyi_butihinda_cds_bu_615fd5	CDS BUHORANA	FOSA	-2.637500	30.355400	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
199	73	s_muyinga_bds_giteranyi_butihinda_cds_bu_a1078f	CDS BUTIHINDA	FOSA	-2.761400	30.316800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
200	73	s_muyinga_bds_giteranyi_butihinda_cds_ca_d9b282	CDS CAGIZO	FOSA	-2.661100	30.309900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
201	73	s_muyinga_bds_giteranyi_butihinda_cds_ra_7f22da	CDS RABIRO	FOSA	-2.641800	30.395800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
202	73	s_muyinga_bds_giteranyi_butihinda_cds_rw_763673	CDS RWAMFU	FOSA	-2.737900	30.361600	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
203	74	s_muyinga_bds_giteranyi_giteranyi_cds_gi_6c4b0d	CDS GITERANYI	FOSA	-2.481300	30.463600	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
204	74	s_muyinga_bds_giteranyi_giteranyi_cds_ki_55ed8f	CDS KIDASHA	FOSA	-2.408000	30.420700	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
205	74	s_muyinga_bds_giteranyi_giteranyi_cds_mu_e5b9d0	CDS MUGANO	FOSA	-2.587700	30.433100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
206	74	s_muyinga_bds_giteranyi_giteranyi_cds_ru_5b0d36	CDS RUZO HOME	FOSA	-2.397000	30.439300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
207	74	s_muyinga_bds_giteranyi_giteranyi_cds_ru_ccfb3b	CDS RUZO	FOSA	-2.397000	30.439300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
208	75	s_muyinga_bds_muyinga_buhinyuza_cds_gita_b96577	CDS GITARAMUKA	FOSA	-2.922700	30.399400	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
209	75	s_muyinga_bds_muyinga_buhinyuza_cds_kara_8e13b1	CDS KARA	FOSA	-2.979000	30.290300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
210	75	s_muyinga_bds_muyinga_buhinyuza_cds_kibi_980d86	CDS KIBIMBA	FOSA	-3.026500	30.360200	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
211	75	s_muyinga_bds_muyinga_buhinyuza_cds_mura_061842	CDS MURAMBA	FOSA	-2.986500	30.353300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
212	75	s_muyinga_bds_muyinga_buhinyuza_cds_nyar_69bf67	CDS NYARUHENGERI	FOSA	-3.056600	30.351100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
213	75	s_muyinga_bds_muyinga_buhinyuza_cds_nyar_c1ff2d	CDS NYARUNAZI	FOSA	-2.999700	30.377400	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
214	75	s_muyinga_bds_muyinga_buhinyuza_cds_rugo_2fcd08	CDS RUGONGO	FOSA	-2.997800	30.321800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
215	76	s_muyinga_bds_muyinga_muyinga_cds_cumba_3d49d0	CDS CUMBA	FOSA	-2.919900	30.308100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
216	76	s_muyinga_bds_muyinga_muyinga_cds_gatong_577d42	CDS GATONGATI	FOSA	-2.751400	30.381100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
217	76	s_muyinga_bds_muyinga_muyinga_cds_kayenz_532bdb	CDS KAYENZI	FOSA	-2.895900	30.356000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
218	76	s_muyinga_bds_muyinga_muyinga_cds_kibong_764021	CDS KIBONGERA	FOSA	-2.868200	30.378400	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
219	76	s_muyinga_bds_muyinga_muyinga_cds_kinazi_e23817	CDS KINAZI	FOSA	-2.702100	30.406700	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
220	76	s_muyinga_bds_muyinga_muyinga_cds_kiring_671889	CDS KIRINGANIRE	FOSA	-2.940900	30.275700	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
221	76	s_muyinga_bds_muyinga_muyinga_cds_munaga_0e3771	CDS MUNAGANO	FOSA	-2.786600	30.394900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
222	76	s_muyinga_bds_muyinga_muyinga_cds_murama_2640bd	CDS MURAMA	FOSA	-2.696800	30.472500	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
223	77	s_muyinga_bds_muyinga_mwakiro_cds_bonero_279760	CDS BONERO	FOSA	-3.043700	30.312600	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
224	77	s_muyinga_bds_muyinga_mwakiro_cds_kiyanz_d7686f	CDS KIYANZA	FOSA	-3.090800	30.336900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
225	77	s_muyinga_bds_muyinga_mwakiro_cds_mwakir_b8b721	CDS MWAKIRO	FOSA	-3.129800	30.289500	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
226	77	s_muyinga_bds_muyinga_mwakiro_cds_rugaba_a3136e	CDS RUGABANO	FOSA	-3.087100	30.273800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
227	78	s_muyinga_buhinyuza_buhinyuza_kara_326ffa	KARA	ECOFO	-2.986385	30.292662	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
228	78	s_muyinga_buhinyuza_buhinyuza_mabago_2b9fa5	MABAGO	ECOFO	-3.021647	30.334716	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
229	78	s_muyinga_buhinyuza_buhinyuza_ntobwe_c9a427	NTOBWE	ECOFO	-2.936214	30.391089	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
230	79	s_muyinga_gashoho_gashoho_burambira_454935	BURAMBIRA	ECOFO	-2.728000	30.154000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
232	79	s_muyinga_gashoho_gashoho_gisanze_ii_b565c5	GISANZE II	ECOFO	-2.779170	30.181752	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
233	79	s_muyinga_gashoho_gashoho_gisanze_iii_0adf38	GISANZE III	ECOFO	-2.779170	30.181752	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
234	79	s_muyinga_gashoho_gashoho_gisebeyi_b9e037	GISEBEYI	ECOFO	-2.811000	30.174000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
235	80	s_muyinga_gashoho_gasorwe_kinyami_6e29f6	KINYAMI	ECOFO	-2.795000	30.149000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
236	80	s_muyinga_gashoho_gasorwe_kobero_66235f	KOBERO	ECOFO	-2.771000	30.158000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
237	81	s_muyinga_gashoho_muyinga_muruta_7edc27	MURUTA	ECOFO	-2.817000	30.116000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
238	81	s_muyinga_gashoho_muyinga_musama_f4f2fb	MUSAMA	ECOFO	-2.717000	30.210000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
239	82	s_muyinga_gasorwe_muyinga_buringa_db5600	BURINGA	ECOFO	-2.890704	30.200001	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
240	83	s_muyinga_gasorwe_mwakiro_bihogo_i_ebb9ac	BIHOGO I	ECOFO	-2.885000	30.208000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
241	83	s_muyinga_gasorwe_mwakiro_rusimbuko_bdaf3d	RUSIMBUKO	ECOFO	-2.890706	30.199935	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
242	84	s_muyinga_giteranyi_giteranyi_rubenga_0d6798	RUBENGA	ECOFO	-2.558000	30.433000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
243	85	s_muyinga_giteranyi_mwakiro_mugano_150c85	MUGANO	ECOFO	-2.589000	30.432000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
244	86	s_muyinga_muyinga_muyinga_butihinda_6e8859	BUTIHINDA	ECOFO	-2.647000	30.200000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
245	86	s_muyinga_muyinga_muyinga_bwica_01c682	BWICA	ECOFO	-2.896689	30.285062	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
246	86	s_muyinga_muyinga_muyinga_mizuga_4632d1	MIZUGA	ECOFO	-2.928000	30.270000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
247	86	s_muyinga_muyinga_muyinga_musenyi_bf62ce	MUSENYI	ECOFO	-2.754470	29.077184	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
248	86	s_muyinga_muyinga_muyinga_nyamirambo_5c12c8	NYAMIRAMBO	ECOFO	-2.938762	29.425698	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
249	87	s_muyinga_mwakiro_mwakiro_bonero_mwakiro_5bb6c5	BONERO-MWAKIRO	ECOFO	-3.032000	30.312000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
250	87	s_muyinga_mwakiro_mwakiro_gahemba_i_05a510	GAHEMBA I	ECOFO	-3.087000	30.274000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
251	87	s_muyinga_mwakiro_mwakiro_karehe_9f8c74	KAREHE	ECOFO	-3.198233	29.976550	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
252	87	s_muyinga_mwakiro_mwakiro_mukungu_d55898	MUKUNGU	ECOFO	-3.042903	30.311506	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
253	87	s_muyinga_mwakiro_mwakiro_mwakiro_i_9f2fb2	MWAKIRO I	ECOFO	-3.132000	30.293000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
254	87	s_muyinga_mwakiro_mwakiro_rusheri_1_cbc465	RUSHERI 1	ECOFO	-3.099000	30.252000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
255	87	s_muyinga_mwakiro_mwakiro_rusheri_ii_de2df1	RUSHERI II	ECOFO	-3.108346	30.238329	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
256	88	s_mwaro_bds_fota_gisozi_gitara_b2c5d2	GITARA	FOSA	-3.556390	29.636590	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
257	88	s_mwaro_bds_fota_gisozi_kibimba_622c6d	KIBIMBA	FOSA	-3.583210	29.628480	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
258	89	s_mwaro_bds_fota_ndava_buziracanda_b54361	BUZIRACANDA	FOSA	\N	29.736200	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
259	89	s_mwaro_bds_fota_ndava_ndava_5f4dbe	NDAVA	FOSA	-3.377778	29.779884	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
260	89	s_mwaro_bds_fota_ndava_nyabisaka_619d16	NYABISAKA	FOSA	-3.331480	29.822330	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
261	90	s_mwaro_bds_fota_rusaka_murambi_3fb26a	MURAMBI	FOSA	-3.380190	29.607720	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
262	90	s_mwaro_bds_fota_rusaka_rwintare_012fe1	RWINTARE	FOSA	-3.517690	29.659260	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
263	90	s_mwaro_bds_fota_rusaka_yanza_861456	YANZA	FOSA	-3.390010	29.604556	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
264	91	s_mwaro_bds_kibumbu_bisoro_buburu_3c2257	BUBURU	FOSA	-3.752660	29.697630	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
265	91	s_mwaro_bds_kibumbu_bisoro_rorero_3e6025	RORERO	FOSA	-3.568170	29.740250	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
266	92	s_mwaro_bds_kibumbu_kayokwe_gatwe_807263	GATWE	FOSA	-3.562000	29.731400	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
267	92	s_mwaro_bds_kibumbu_kayokwe_kinyonzo_f26a87	KINYONZO	FOSA	-3.470200	29.808520	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
268	92	s_mwaro_bds_kibumbu_kayokwe_rutyazo_b5ae1a	RUTYAZO	FOSA	-3.440100	29.703370	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
269	93	s_mwaro_bds_kibumbu_nyabihanga_centre_me_eeb996	CENTRE MÉDICAL MISUHUKO	FOSA	-3.411330	29.854820	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
270	93	s_mwaro_bds_kibumbu_nyabihanga_kibungere_7ae9bf	KIBUNGERE	FOSA	-3.540910	30.046480	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
271	93	s_mwaro_bds_kibumbu_nyabihanga_kirambi_db1399	KIRAMBI	FOSA	-3.422260	29.918590	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
272	93	s_mwaro_bds_kibumbu_nyabihanga_munago_36494a	MUNAGO	FOSA	-3.522010	29.844450	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
273	93	s_mwaro_bds_kibumbu_nyabihanga_nyakaraye_a3fd6b	NYAKARAYE	FOSA	-3.431384	29.788742	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
274	94	s_ngozi_bds_buye_gashikanwa_cds_gatobo_acc70b	CDS GATOBO	FOSA	-2.862970	29.955800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
275	94	s_ngozi_bds_buye_gashikanwa_cds_sabunda_9fa08b	CDS SABUNDA	FOSA	-2.950700	29.910240	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
276	95	s_ngozi_bds_buye_mwumba_cds_buziragahama_f16425	CDS BUZIRAGAHAMA	FOSA	-2.806170	29.778910	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
277	95	s_ngozi_bds_buye_mwumba_cds_kagozi_f74e06	CDS KAGOZI	FOSA	-2.841430	29.765160	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
278	96	s_ngozi_bds_buye_nyamurenza_cds_kagoma_69f14a	CDS KAGOMA	FOSA	-2.850160	29.831070	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
279	96	s_ngozi_bds_buye_nyamurenza_cds_kinyovu_2f5fe8	CDS KINYOVU	FOSA	-2.822280	29.917460	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
280	96	s_ngozi_bds_buye_nyamurenza_hc_nyamurenz_bf39a6	HC NYAMURENZA	FOSA	-2.799390	29.889900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
281	97	s_ngozi_bds_kiremba_kiremba_cds_kibuye_b59879	CDS KIBUYE	FOSA	-2.776230	30.078960	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
282	97	s_ngozi_bds_kiremba_kiremba_cds_nyamarob_723a87	CDS NYAMAROBE	FOSA	-2.786670	30.048620	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
283	97	s_ngozi_bds_kiremba_kiremba_hc_gakere_60ba41	HC GAKERE	FOSA	-2.843140	30.057680	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
284	98	s_ngozi_bds_kiremba_marangara_bisiga_8d5cfe	BISIGA	FOSA	-2.696581	29.979279	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
285	98	s_ngozi_bds_kiremba_marangara_cds_higiro_9507c9	CDS HIGIRO	FOSA	-2.788710	29.919780	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
286	98	s_ngozi_bds_kiremba_marangara_cds_masama_a62077	CDS MASAMA	FOSA	-2.687020	29.956740	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
287	98	s_ngozi_bds_kiremba_marangara_cds_ndihwe_3aa62e	CDS NDIHWE	FOSA	-2.752780	30.037660	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
288	98	s_ngozi_bds_kiremba_marangara_nyamugari_1b9e9b	NYAMUGARI	FOSA	-2.755085	29.934710	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
289	99	s_ngozi_bds_kiremba_tangara_cds_gasezerw_bddce4	CDS GASEZERWA	FOSA	-2.894299	30.111694	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
290	99	s_ngozi_bds_kiremba_tangara_cds_gisha_922a67	CDS GISHA	FOSA	-2.934550	29.951040	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
291	99	s_ngozi_bds_kiremba_tangara_cds_kananira_8ef411	CDS KANANIRA	FOSA	-2.941160	30.128480	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
292	99	s_ngozi_bds_kiremba_tangara_cds_kigomero_5f093e	CDS KIGOMERO	FOSA	-3.041200	29.313070	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
293	99	s_ngozi_bds_kiremba_tangara_cds_nyagatov_ad4dea	CDS NYAGATOVU	FOSA	-2.875390	30.162270	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
294	100	s_ngozi_bds_ngozi_busiga_cds_bigera_cea465	CDS BIGERA	FOSA	-2.867080	29.683740	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
295	100	s_ngozi_bds_ngozi_busiga_cds_kinyami_98e046	CDS KINYAMI	FOSA	-2.825310	29.681320	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
296	100	s_ngozi_bds_ngozi_busiga_cds_nyange_b8983f	CDS NYANGE	FOSA	-2.899240	29.692100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
297	101	s_ngozi_bds_ngozi_ngozi_cds_gakeceri_c71092	CDS GAKECERI	FOSA	-2.899250	29.773530	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
298	101	s_ngozi_bds_ngozi_ngozi_cds_makaba_7c8c53	CDS MAKABA	FOSA	-2.992610	29.831250	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
299	101	s_ngozi_bds_ngozi_ngozi_cds_mugomera_a41f86	CDS MUGOMERA	FOSA	-2.980620	29.988680	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
300	101	s_ngozi_bds_ngozi_ngozi_cds_mwungere_32de17	CDS MWUNGERE	FOSA	-2.939780	29.788610	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
301	101	s_ngozi_bds_ngozi_ngozi_cds_shango_f21747	CDS SHANGO	FOSA	-2.945990	29.834520	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
302	102	s_ngozi_bds_ngozi_ruhororo_cds_mubanga2_ec196f	CDS MUBANGA2	FOSA	-2.981790	29.962550	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
303	102	s_ngozi_bds_ngozi_ruhororo_cds_ruyaga_a5f766	CDS RUYAGA	FOSA	-3.011110	29.910620	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
304	102	s_ngozi_bds_ngozi_ruhororo_cds_taba1_71ecd3	CDS TABA1	FOSA	-2.953280	29.979810	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
305	102	s_ngozi_bds_ngozi_ruhororo_hc_mubanga1_003e6f	HC MUBANGA1	FOSA	-3.009970	29.963430	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
306	103	s_ngozi_gashikanwa_gashikanwa_gatabo_daa08d	GATABO	ECOFO	-2.927000	29.938000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
307	103	s_ngozi_gashikanwa_gashikanwa_gatobo_99004d	GATOBO	ECOFO	-2.879000	29.735000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
308	103	s_ngozi_gashikanwa_gashikanwa_rutambwe_2_53c0c2	RUTAMBWE 2	ECOFO	-2.925000	29.931000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
309	104	s_ngozi_ruhororo_ruhororo_cagura_411822	CAGURA	ECOFO	-3.041000	29.907000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
310	104	s_ngozi_ruhororo_ruhororo_gitamo_3cb04d	GITAMO	ECOFO	-3.083000	29.914000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
311	105	s_rumonge_bds_bugarama_bugarama_cds_cash_3ab672	CDS CASHI	FOSA	-3.678800	29.329800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
312	105	s_rumonge_bds_bugarama_bugarama_cds_rute_b35662	CDS RUTEME	FOSA	-3.693400	29.480000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
313	106	s_rumonge_bds_bugarama_burambi_cds_maram_7b16d3	CDS MARAMVYA	FOSA	-3.737500	29.468100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
314	106	s_rumonge_bds_bugarama_burambi_cds_mariz_5b8d45	CDS MARIZA	FOSA	-3.766700	29.424300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
315	106	s_rumonge_bds_bugarama_burambi_cds_muyan_bb304b	CDS MUYANGE	FOSA	-3.822200	29.477100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
316	106	s_rumonge_bds_bugarama_burambi_cds_ruhor_937731	CDS RUHORA	FOSA	-3.820100	29.505500	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
317	107	s_rumonge_bds_bugarama_muhuta_cds_mubang_9dd03a	CDS MUBANGA	FOSA	-3.641300	29.369200	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
318	107	s_rumonge_bds_bugarama_muhuta_cds_muhuta_d2c3a3	CDS MUHUTA	FOSA	-3.615800	29.393200	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
319	107	s_rumonge_bds_bugarama_muhuta_cds_rutong_02244c	CDS RUTONGO	FOSA	-3.637900	29.456000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
320	108	s_rumonge_bds_rumonge_buyengero_cds_kigo_420974	CDS KIGONGO	FOSA	-3.877800	29.559100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
321	108	s_rumonge_bds_rumonge_buyengero_cds_kina_5616e8	CDS KINAMA	FOSA	-3.939500	29.477900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
322	108	s_rumonge_bds_rumonge_buyengero_cds_kivo_a9b613	CDS KIVOGA	FOSA	-3.816000	29.486800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
323	108	s_rumonge_bds_rumonge_buyengero_cds_kizu_9704ea	CDS KIZUGA	FOSA	-3.761900	29.545200	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
324	108	s_rumonge_bds_rumonge_buyengero_cds_mude_08e114	CDS MUDENDE	FOSA	-3.885750	29.517380	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
325	108	s_rumonge_bds_rumonge_buyengero_cds_sebe_fcc31d	CDS SEBEYI	FOSA	-3.867000	29.515100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
326	109	s_rumonge_bds_rumonge_rumonge_cds_mitont_4704dc	CDS MITONTO	FOSA	-3.945100	29.448600	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
327	109	s_rumonge_bds_rumonge_rumonge_cds_muhuzu_f33902	CDS MUHUZU	FOSA	-3.643330	29.836900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
328	109	s_rumonge_bds_rumonge_rumonge_cds_nyagas_e053dc	CDS NYAGASAKA	FOSA	-3.967300	29.533300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
329	110	s_rutana_bds_gihofi_bukemba_cds_bugiga_869b4b	CDS BUGIGA	FOSA	-3.986500	30.029600	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
330	110	s_rutana_bds_gihofi_bukemba_cds_butare_fcb2fa	CDS BUTARE	FOSA	-3.996700	29.987100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
331	110	s_rutana_bds_gihofi_bukemba_cds_kabanga_cfcf39	CDS KABANGA	FOSA	-4.036200	30.082500	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
332	110	s_rutana_bds_gihofi_bukemba_cds_ruranga_8f347d	CDS RURANGA	FOSA	-4.026100	30.017800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
333	111	s_rutana_bds_gihofi_giharo_cds_butezi_ae5703	CDS BUTEZI	FOSA	-3.854200	30.217800	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
334	111	s_rutana_bds_gihofi_giharo_cds_giharo_83d530	CDS GIHARO	FOSA	-3.781300	30.228500	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
335	111	s_rutana_bds_gihofi_giharo_cds_muhafu_29a4e5	CDS MUHAFU	FOSA	-3.939900	30.174000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
336	111	s_rutana_bds_gihofi_giharo_cds_ngomante_05dac0	CDS NGOMANTE	FOSA	-3.748800	30.366700	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
337	111	s_rutana_bds_gihofi_giharo_cds_nyembuye_7411fb	CDS NYEMBUYE	FOSA	-9.954200	30.087400	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
338	112	s_rutana_bds_gihofi_gitanga_cds_gakwende_b4b716	CDS GAKWENDE	FOSA	-3.959000	29.872900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
339	112	s_rutana_bds_gihofi_gitanga_cds_nyabiken_855078	CDS NYABIKENKE	FOSA	-3.929700	29.905300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
340	112	s_rutana_bds_gihofi_gitanga_cds_nyakugum_2f9c6a	CDS NYAKUGUMA	FOSA	-4.004600	29.868100	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
341	113	s_rutana_bds_rutana_musongati_cds_gataka_014158	CDS GATAKAZI	FOSA	-3.657400	30.106200	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
342	113	s_rutana_bds_rutana_musongati_cds_musong_c21df3	CDS MUSONGATI	FOSA	-3.727400	30.101300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
343	113	s_rutana_bds_rutana_musongati_cds_rusunu_33e756	CDS RUSUNU	FOSA	-3.685100	30.143300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
344	114	s_rutana_bds_rutana_rutana_cds_gasakuza_b7f774	CDS GASAKUZA	FOSA	-3.826000	30.028600	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
345	114	s_rutana_bds_rutana_rutana_cds_museno_422d2d	CDS MUSENO	FOSA	-3.942100	29.953900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
346	114	s_rutana_bds_rutana_rutana_cds_nyamure_2409df	CDS NYAMURE	FOSA	-3.802300	29.974300	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
347	114	s_rutana_bds_rutana_rutana_hc_rushungura_d2bdb5	HC RUSHUNGURA	FOSA	-3.904700	30.019900	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
348	115	s_ruyigi_bds_butezi_butaganzwa_cds_biyog_b84c76	CDS BIYOGWA	FOSA	-3.386111	30.193056	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
349	115	s_ruyigi_bds_butezi_butaganzwa_cds_gakon_4608f9	CDS GAKONKO	FOSA	-3.642810	30.133130	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
350	115	s_ruyigi_bds_butezi_butaganzwa_cds_mugeg_024d0e	CDS MUGEGE	FOSA	-3.584750	30.193960	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
351	115	s_ruyigi_bds_butezi_butaganzwa_cds_rugon_1ec8fd	CDS RUGONGO	FOSA	-3.455660	30.163270	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
352	116	s_ruyigi_bds_butezi_muyinga_cds_burenza_d344ef	CDS BURENZA	FOSA	-3.484570	30.106060	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
353	117	s_ruyigi_bds_butezi_mwakiro_cds_kwisumo_9c4f7a	CDS KWISUMO	FOSA	-3.362090	30.269070	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
354	118	s_ruyigi_bds_gisuru_gisuru_cds_kabingo_b1e59a	CDS KABINGO	FOSA	-3.388056	30.549722	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
355	118	s_ruyigi_bds_gisuru_gisuru_cds_kabuyenge_d847ac	CDS KABUYENGE	FOSA	-3.455700	30.499930	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
356	118	s_ruyigi_bds_gisuru_gisuru_cds_kingoro_d9f95f	CDS KINGORO	FOSA	-3.475000	30.573889	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
357	118	s_ruyigi_bds_gisuru_gisuru_cds_ruyaga_8031e6	CDS RUYAGA	FOSA	-3.369430	30.511520	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
358	118	s_ruyigi_bds_gisuru_gisuru_cds_yogero_4085c3	CDS YOGERO	FOSA	-3.516600	30.460770	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
359	119	s_ruyigi_bds_gisuru_mwakiro_cds_nyabigoz_b0909e	CDS NYABIGOZI	FOSA	-3.402190	30.457210	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
360	119	s_ruyigi_bds_gisuru_mwakiro_cds_nyabitar_e0a75a	CDS NYABITARE	FOSA	-3.478130	30.381920	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
361	120	s_ruyigi_bds_kinyinya_kinyinya_cds_kaban_95e362	CDS KABANGA	FOSA	-3.628820	30.407080	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
362	120	s_ruyigi_bds_kinyinya_kinyinya_cds_karin_be8512	CDS KARINDO	FOSA	-3.605000	30.351111	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
363	120	s_ruyigi_bds_kinyinya_kinyinya_cds_mayan_0249bf	CDS MAYANZA	FOSA	-3.661220	30.339400	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
364	120	s_ruyigi_bds_kinyinya_kinyinya_cds_musum_69ad89	CDS MUSUMBA	FOSA	-3.559060	30.345710	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
365	121	s_ruyigi_bds_kinyinya_nyabitsinda_cds_ny_686dd5	CDS NYARUGANDA	FOSA	-3.652120	30.191160	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
366	122	s_ruyigi_bds_ruyigi_bweru_cds_kirambi_86c215	CDS KIRAMBI	FOSA	-3.319830	30.470540	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
367	122	s_ruyigi_bds_ruyigi_bweru_cds_mubavu_8c2c2e	CDS MUBAVU	FOSA	-3.329880	30.399240	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
368	123	s_ruyigi_bds_ruyigi_ruyigi_cds_buruhukir_551951	CDS BURUHUKIRO	FOSA	-3.402190	30.457210	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
369	123	s_ruyigi_bds_ruyigi_ruyigi_cds_dutwe_178a66	CDS DUTWE	FOSA	-3.443700	30.314000	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
370	123	s_ruyigi_bds_ruyigi_ruyigi_cds_kigamba_a691f7	CDS KIGAMBA	FOSA	-3.416610	30.236600	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
371	123	s_ruyigi_bds_ruyigi_ruyigi_cds_nyagutoha_e270f2	CDS NYAGUTOHA	FOSA	-3.431820	30.352680	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
\.


--
-- TOC entry 5153 (class 0 OID 69428)
-- Dependencies: 771
-- Data for Name: site_reference; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.site_reference (site_reference_id, site_id, code_odk, nom_reference, phase, entreprise, lot, option_reference, actif, created_at, updated_at) FROM stdin;
1	149	r_bi_001_nyabikere_kibuye_fosa2_b204ad	BI-001-Nyabikere-Kibuye-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
2	228	r_bi_003_buhinyuza_mabago_es1_7adcc8	BI-003-Buhinyuza- Mabago-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
3	147	r_bi_003_nyabikere_gasera_fosa2_2c056a	BI-003-Nyabikere-Gasera-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
4	148	r_bi_004_nyabikere_gisimbawaga_fosa2_4a28f5	BI-004-Nyabikere-Gisimbawaga-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
5	229	r_bi_005_buhinyuza_ntobwe_es1_0b16c9	BI-005-Buhinyuza- Ntobwe-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
6	150	r_bi_005_nyabikere_sagara_fosa2_c424ff	BI-005-Nyabikere-Sagara-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
7	151	r_bi_006_nyabikere_mazita_fosa2_31bbc2	BI-006-Nyabikere-Mazita-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
8	153	r_bi_007_nyabikere_rugwiza_fosa2_24d34a	BI-007-Nyabikere-Rugwiza-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
9	152	r_bi_008_nyabikere_nyarunazi_fosa4_8527ca	BI-008-Nyabikere-Nyarunazi-FOSA4	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
10	143	r_bi_009_nyabikere_kivoga_fosa2_62fb99	BI-009-Nyabikere-Kivoga-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
11	145	r_bi_010_nyabikere_ruganira_fosa2_f136e7	BI-010-Nyabikere-Ruganira-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
12	146	r_bi_011_nyabikere_rusamaza_fosa2_9a9895	BI-011-Nyabikere-Rusamaza-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
13	144	r_bi_012_nyabikere_mugogo_fosa4_17720f	BI-012-Nyabikere-Mugogo-FOSA4	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
14	154	r_bi_013_nyabikere_gikombe_fosa2_2fa505	BI-013-Nyabikere-Gikombe-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
15	155	r_bi_014_nyabikere_nyarurambi_fosa2_d3c0d6	BI-014-Nyabikere-Nyarurambi-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
16	141	r_bi_016_buhiga_ntunda_fosa2_e30b93	BI-016-Buhiga-Ntunda-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
17	142	r_bi_018_buhiga_nyakabugu_fosa3_e28a59	BI-018-Buhiga-Nyakabugu-FOSA3	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
18	138	r_bi_019_buhiga_rudaraza_fosa2_59cd97	BI-019-Buhiga-Rudaraza-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
19	139	r_bi_020_buhiga_rukamba_fosa2_a07eac	BI-020-Buhiga-Rukamba-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
20	137	r_bi_021_buhiga_kanyange_fosa2_7fcd99	BI-021-Buhiga-Kanyange-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
21	140	r_bi_022_buhiga_rutonganikwa_fosa4_76c55c	BI-022-Buhiga-Rutonganikwa-FOSA4	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
22	135	r_bi_023_buhiga_masabo_fosa2_e1535e	BI-023-Buhiga-Masabo-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
23	132	r_bi_024_buhiga_bihemba_fosa2_d9a7d4	BI-024-Buhiga-Bihemba-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
24	133	r_bi_025_buhiga_buhindye_fosa2_532bd7	BI-025-Buhiga-Buhindye-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
25	134	r_bi_026_buhiga_kiranda_fosa2_8a255c	BI-026-Buhiga-Kiranda-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
26	230	r_bi_026_gashoho_burambira_es1_3da08c	BI-026-Gashoho-Burambira-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
27	136	r_bi_027_buhiga_rugazi_fosa4_975d00	BI-027-Buhiga-Rugazi-FOSA4	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
28	231	r_bi_027_gashoho_buvumbi_es1_dc08a9	BI-027-Gashoho-Buvumbi-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
29	232	r_bi_029_gashoho_gisanze_ii_es1_5ce006	BI-029-Gashoho-Gisanze Ii-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
30	233	r_bi_030_gashoho_gisanze_iii_es1_5ac09f	BI-030-Gashoho-Gisanze Iii-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
31	189	r_bi_030_nyanza_lac_gishiha_fosa2_b70594	BI-030-Nyanza Lac-Gishiha-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
32	234	r_bi_031_gashoho_gisebeyi_es1_43f16b	BI-031-Gashoho-Gisebeyi-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
33	235	r_bi_032_gashoho_kinyami_es1_defffa	BI-032-Gashoho-Kinyami-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
34	236	r_bi_033_gashoho_kobero_es1_9c2709	BI-033-Gashoho-Kobero-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
35	188	r_bi_033_nyanza_lac_gikuzi_fosa4_bbecd9	BI-033-Nyanza Lac-Gikuzi-FOSA4	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
36	184	r_bi_034_nyanza_lac_gitara_fosa2_e35f96	BI-034-Nyanza Lac-Gitara-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
37	185	r_bi_035_nyanza_lac_musenyi_fosa3_514895	BI-035-Nyanza Lac-Musenyi-FOSA3	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
38	237	r_bi_036_gashoho_muruta_es1_0cbeee	BI-036-Gashoho-Muruta-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
39	238	r_bi_037_gashoho_musama_es1_a0bb85	BI-037-Gashoho-Musama-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
40	186	r_bi_037_nyanza_lac_nyabutare_fosa2_6e9462	BI-037-Nyanza Lac-Nyabutare-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
41	187	r_bi_038_nyanza_lac_ruvumera_fosa1_40a9a0	BI-038-Nyanza Lac-Ruvumera-FOSA1	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
42	239	r_bi_039_gasorwe_buringa_ec1_759b0e	BI-039-Gasorwe- Buringa-EC1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
43	241	r_bi_041_gasorwe_rusimbuko_es1_3c6b87	BI-041-Gasorwe- Rusimbuko-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
44	240	r_bi_042_gasorwe_bihogo_i_es1_abc6f3	BI-042-Gasorwe-Bihogo I-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
45	177	r_bi_045_makamba_kivoga_fosa2_88de42	BI-045-Makamba-Kivoga-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
46	179	r_bi_046_makamba_migongo_fosa2_19ce69	BI-046-Makamba-Migongo-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
47	178	r_bi_047_makamba_kiyange_fosa2_06949d	BI-047-Makamba-Kiyange-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
48	180	r_bi_048_makamba_ps_jimbi_fosa2_9dc401	BI-048-Makamba-Ps Jimbi-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
49	176	r_bi_049_makamba_bukeye_i_fosa4_0d3314	BI-049-Makamba-Bukeye I-FOSA4	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
50	173	r_bi_050_makamba_muhama_fosa2_cd9cbd	BI-050-Makamba-Muhama-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
51	172	r_bi_051_makamba_mayange_fosa3_f621fa	BI-051-Makamba-Mayange-FOSA3	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
52	171	r_bi_052_makamba_dunga_fosa2_8e452e	BI-052-Makamba-Dunga-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
53	174	r_bi_053_makamba_nyantakara_fosa2_f8010a	BI-053-Makamba-Nyantakara-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
54	175	r_bi_054_makamba_hc_mugeni_fosa3_41e9b3	BI-054-Makamba-Hc Mugeni-FOSA3	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
55	182	r_bi_055_makamba_gisenyi_fosa2_342cca	BI-055-Makamba-Gisenyi-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
56	243	r_bi_056_giteranyi_mugano_es1_16ebab	BI-056-Giteranyi-Mugano-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
57	181	r_bi_056_makamba_canda_fosa2_50d13e	BI-056-Makamba-Canda-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
58	183	r_bi_057_makamba_muresi_fosa2_574ce0	BI-057-Makamba-Muresi-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
59	215	r_bi_058_muyinga_cumba_fosa2_b53161	BI-058-Muyinga-Cumba-FOSA2	A	S23	all	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
60	242	r_bi_059_giteranyi_rubenga_es1_98b42f	BI-059-Giteranyi-Rubenga-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
61	216	r_bi_060_muyinga_gatongati_fosa2_f31140	BI-060-Muyinga-Gatongati-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
62	217	r_bi_061_muyinga_kayenzi_fosa2_cd7fb7	BI-061-Muyinga-Kayenzi-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
63	218	r_bi_062_muyinga_kibongera_fosa2_e943e5	BI-062-Muyinga-Kibongera-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
64	220	r_bi_063_muyinga_kiringanire_fosa2_4fa853	BI-063-Muyinga-Kiringanire-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
65	244	r_bi_064_muyinga_butihinda_es1_29f022	BI-064-Muyinga- Butihinda-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
66	221	r_bi_064_muyinga_munagano_fosa2_eb4d05	BI-064-Muyinga-Munagano-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
67	246	r_bi_065_muyinga_mizuga_ec1_0823b6	BI-065-Muyinga- Mizuga-EC1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
68	222	r_bi_065_muyinga_murama_fosa2_e7135a	BI-065-Muyinga-Murama-FOSA2	A	S23	all	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
69	219	r_bi_066_muyinga_kinazi_fosa4_cfca42	BI-066-Muyinga-Kinazi-FOSA4	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
70	208	r_bi_067_muyinga_gitaramuka_fosa2_d7f6ab	BI-067-Muyinga-Gitaramuka-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
71	245	r_bi_068_muyinga_bwica_es1_03d3aa	BI-068-Muyinga-Bwica-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
72	209	r_bi_068_muyinga_kara_fosa2_e639e8	BI-068-Muyinga-Kara-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
73	210	r_bi_069_muyinga_kibimba_fosa2_a2196e	BI-069-Muyinga-Kibimba-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
74	247	r_bi_070_muyinga_musenyi_es1_7dd8b1	BI-070-Muyinga-Musenyi-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
75	212	r_bi_070_muyinga_nyaruhengeri_fosa2_b27848	BI-070-Muyinga-Nyaruhengeri-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
76	248	r_bi_071_muyinga_nyamirambo_ec1_2614f9	BI-071-Muyinga-Nyamirambo-EC1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
77	213	r_bi_071_muyinga_nyarunazi_fosa2_9ceeb9	BI-071-Muyinga-Nyarunazi-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
78	214	r_bi_072_muyinga_rugongo_fosa2_076fe6	BI-072-Muyinga-Rugongo-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
79	211	r_bi_073_muyinga_muramba_fosa4_eb6bf1	BI-073-Muyinga-Muramba-FOSA4	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
80	223	r_bi_074_muyinga_bonero_fosa2_d02395	BI-074-Muyinga-Bonero-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
81	224	r_bi_075_muyinga_kiyanza_fosa2_a1eb30	BI-075-Muyinga-Kiyanza-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
82	252	r_bi_075_mwakiro_mukungu_es1_e42fc2	BI-075-Mwakiro- Mukungu-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
83	226	r_bi_076_muyinga_rugabano_fosa2_9cf602	BI-076-Muyinga-Rugabano-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
84	254	r_bi_076_mwakiro_rusheri_1_es1_f7d388	BI-076-Mwakiro- Rusheri 1-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
85	225	r_bi_077_muyinga_mwakiro_fosa3_e941ae	BI-077-Muyinga-Mwakiro-FOSA3	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
86	249	r_bi_077_mwakiro_bonero_mwakiro_es1_0f3ff1	BI-077-Mwakiro-Bonero-Mwakiro-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
87	202	r_bi_078_giteranyi_rwamfu_fosa2_e47e60	BI-078-Giteranyi-Rwamfu-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
88	250	r_bi_078_mwakiro_gahemba_i_ec1_030362	BI-078-Mwakiro-Gahemba I-EC1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
89	198	r_bi_079_giteranyi_buhorana_fosa2_cd3c94	BI-079-Giteranyi-Buhorana-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
90	199	r_bi_080_giteranyi_butihinda_fosa2_cc28f8	BI-080-Giteranyi-Butihinda-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
91	200	r_bi_081_giteranyi_cagizo_fosa3_ddf3fa	BI-081-Giteranyi-Cagizo-FOSA3	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
92	251	r_bi_081_mwakiro_karehe_es1_4621b2	BI-081-Mwakiro-Karehe-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
93	201	r_bi_083_giteranyi_rabiro_fosa3_1cee1a	BI-083-Giteranyi-Rabiro-FOSA3	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
94	253	r_bi_083_mwakiro_mwakiro_i_es1_882e57	BI-083-Mwakiro-Mwakiro I-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
95	255	r_bi_085_mwakiro_rusheri_ii_es1_be75f9	BI-085-Mwakiro-Rusheri Ii-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
96	205	r_bi_087_giteranyi_mugano_fosa1_06d354	BI-087-Giteranyi-Mugano-FOSA1	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
97	204	r_bi_088_giteranyi_kidasha_fosa2_b3e51d	BI-088-Giteranyi-Kidasha-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
98	207	r_bi_089_giteranyi_ruzo_fosa3_cc7864	BI-089-Giteranyi-Ruzo-FOSA3	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
99	203	r_bi_093_giteranyi_giteranyi_fosa4_135739	BI-093-Giteranyi-Giteranyi-FOSA4	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
100	192	r_bi_094_gashoho_mirwa_fosa2_d733e0	BI-094-Gashoho-Mirwa-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
101	193	r_bi_095_gashoho_musama_fosa2_047810	BI-095-Gashoho-Musama-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
102	190	r_bi_096_gashoho_bonero_fosa2_1ac868	BI-096-Gashoho-Bonero-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
103	191	r_bi_097_gashoho_gisabazuba_fosa2_cd3c9c	BI-097-Gashoho-Gisabazuba-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
104	194	r_bi_098_gashoho_hc_nyagatovu_fosa4_30d2ff	BI-098-Gashoho-Hc Nyagatovu-FOSA4	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
105	197	r_bi_099_gashoho_nyungu_fosa2_8e8dc2	BI-099-Gashoho-Nyungu-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
106	306	r_bi_100_gashikanwa_gatabo_es1_78483f	BI-100-Gashikanwa-Gatabo-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
107	196	r_bi_100_gashoho_karama_fosa1_7fa5df	BI-100-Gashoho-Karama-FOSA1	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
108	307	r_bi_101_gashikanwa_gatobo_es1_a8ac81	BI-101-Gashikanwa-Gatobo-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
109	195	r_bi_101_gashoho_buzibira_fosa2_9a7da1	BI-101-Gashoho-Buzibira-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
110	311	r_bi_104_bugarama_cashi_fosa2_15fc5b	BI-104-Bugarama-Cashi-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
111	312	r_bi_105_bugarama_ruteme_fosa1_9d5b15	BI-105-Bugarama-Ruteme-FOSA1	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
112	308	r_bi_105_gashikanwa_rutambwe_2_es1_6efee2	BI-105-Gashikanwa-Rutambwe 2-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
113	313	r_bi_107_bugarama_maramvya_fosa1_a2956e	BI-107-Bugarama-Maramvya-FOSA1	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
114	314	r_bi_108_bugarama_mariza_fosa1_c9908f	BI-108-Bugarama-Mariza-FOSA1	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
115	316	r_bi_110_bugarama_ruhora_fosa2_6e3e0b	BI-110-Bugarama-Ruhora-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
116	315	r_bi_111_bugarama_muyange_fosa4_5c5705	BI-111-Bugarama-Muyange-FOSA4	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
117	319	r_bi_113_bugarama_rutongo_fosa2_b7a46b	BI-113-Bugarama-Rutongo-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
118	317	r_bi_114_bugarama_mubanga_fosa2_400b03	BI-114-Bugarama-Mubanga-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
119	318	r_bi_115_bugarama_muhuta_fosa4_b4dc4c	BI-115-Bugarama-Muhuta-FOSA4	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
120	328	r_bi_117_rumonge_nyagasaka_fosa2_bddba9	BI-117-Rumonge-Nyagasaka-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
121	326	r_bi_119_rumonge_mitonto_fosa2_eec0c4	BI-119-Rumonge-Mitonto-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
122	327	r_bi_122_rumonge_muhuzu_fosa2_d41611	BI-122-Rumonge-Muhuzu-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
123	309	r_bi_125_ruhororo_cagura_es1_7599df	BI-125-Ruhororo-Cagura-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
124	320	r_bi_125_rumonge_kigongo_fosa1_c03498	BI-125-Rumonge-Kigongo-FOSA1	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
125	310	r_bi_126_ruhororo_gitamo_es1_754b2d	BI-126-Ruhororo-Gitamo-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
126	321	r_bi_126_rumonge_kinama_fosa2_c2d536	BI-126-Rumonge-Kinama-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
127	324	r_bi_127_rumonge_mudende_fosa2_ba563a	BI-127-Rumonge-Mudende-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
128	322	r_bi_128_rumonge_kivoga_fosa2_1b93ec	BI-128-Rumonge-Kivoga-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
129	227	r_bi_129_buhinyuza_kara_es1_217b05	BI-129-Buhinyuza- Kara-ES1	C	MPS	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
130	323	r_bi_129_rumonge_kizuga_fosa4_1cdd7b	BI-129-Rumonge-Kizuga-FOSA4	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
131	325	r_bi_130_rumonge_sebeyi_fosa2_9b86da	BI-130-Rumonge-Sebeyi-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
132	331	r_bi_131_gihofi_kabanga_fosa2_34fa34	BI-131-Gihofi-Kabanga-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
133	330	r_bi_132_gihofi_butare_fosa2_88ee56	BI-132-Gihofi-Butare-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
134	329	r_bi_133_gihofi_bugiga_fosa2_6fe1e9	BI-133-Gihofi-Bugiga-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
135	332	r_bi_134_gihofi_ruranga_fosa4_b0f0a4	BI-134-Gihofi-Ruranga-FOSA4	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
136	337	r_bi_135_gihofi_nyembuye_fosa2_e1da49	BI-135-Gihofi-Nyembuye-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
137	336	r_bi_136_gihofi_ngomante_fosa2_124578	BI-136-Gihofi-Ngomante-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
138	334	r_bi_137_gihofi_giharo_fosa2_fb55a9	BI-137-Gihofi-Giharo-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
139	335	r_bi_138_gihofi_muhafu_fosa2_eb3289	BI-138-Gihofi-Muhafu-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
140	333	r_bi_139_gihofi_butezi_fosa4_c12b64	BI-139-Gihofi-Butezi-FOSA4	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
141	340	r_bi_140_gihofi_nyakuguma_fosa1_e90c08	BI-140-Gihofi-Nyakuguma-FOSA1	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
142	338	r_bi_141_gihofi_gakwende_fosa1_a1b8bc	BI-141-Gihofi-Gakwende-FOSA1	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
143	339	r_bi_142_gihofi_nyabikenke_fosa1_a13a7b	BI-142-Gihofi-Nyabikenke-FOSA1	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
144	344	r_bi_143_rutana_gasakuza_fosa2_f47ca3	BI-143-Rutana-Gasakuza-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
145	346	r_bi_144_rutana_nyamure_fosa2_7fb1b3	BI-144-Rutana-Nyamure-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
146	345	r_bi_145_rutana_museno_fosa2_2ef302	BI-145-Rutana-Museno-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
147	347	r_bi_146_rutana_hc_rushungura_fosa3_7b200b	BI-146-Rutana-Hc Rushungura-FOSA3	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
148	342	r_bi_147_rutana_musongati_fosa3_7bb3f6	BI-147-Rutana-Musongati-FOSA3	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
149	341	r_bi_148_rutana_gatakazi_fosa2_acaf06	BI-148-Rutana-Gatakazi-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
150	343	r_bi_149_rutana_rusunu_fosa2_4ad95c	BI-149-Rutana-Rusunu-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
151	26	r_bi_150_isare_rukaramu_fosa2_b7fa9a	BI-150-Isare-Rukaramu-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
152	25	r_bi_151_isare_kirekura_fosa2_262484	BI-151-Isare-Kirekura-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
153	21	r_bi_152_isare_gahabwa_fosa2_3723c3	BI-152-Isare-Gahabwa-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
154	128	r_bi_153_bugendana_kivuvu_ii_ec1_6eef00	BI-153-Bugendana-Kivuvu Ii-EC1	C	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
155	23	r_bi_153_isare_ruhinga_fosa2_fdc2b2	BI-153-Isare-Ruhinga-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
156	22	r_bi_154_isare_hc_muberure_fosa3_3c7076	BI-154-Isare-Hc Muberure-FOSA3	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
157	24	r_bi_155_isare_matyazo_fosa2_fd5eb2	BI-155-Isare-Matyazo-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
158	27	r_bi_156_kabezi_kimina_fosa3_db9946	BI-156-Kabezi-Kimina-FOSA3	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
159	30	r_bi_158_kabezi_mukonko_fosa2_d5b0c0	BI-158-Kabezi-Mukonko-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
160	29	r_bi_159_kabezi_burima_fosa1_4e2cdc	BI-159-Kabezi-Burima-FOSA1	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
161	32	r_bi_160_rwibaga_nyabibondo_fosa2_1389c5	BI-160-Rwibaga-Nyabibondo-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
162	31	r_bi_161_rwibaga_kankima_fosa1_efca3e	BI-161-Rwibaga-Kankima-FOSA1	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
163	2	r_bi_162_bubanza_ngara_fosa2_6fc233	BI-162-Bubanza-Ngara-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
164	1	r_bi_163_bubanza_buvyuko_fosa2_6bec33	BI-163-Bubanza-Buvyuko-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
165	3	r_bi_164_bubanza_gitanga_fosa2_27cf21	BI-164-Bubanza-Gitanga-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
166	4	r_bi_165_bubanza_zina_fosa2_574a88	BI-165-Bubanza-Zina-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
167	5	r_bi_166_bubanza_buhurika_fosa2_fcabf4	BI-166-Bubanza-Buhurika-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
168	6	r_bi_167_bubanza_rugeyo_fosa2_084e12	BI-167-Bubanza-Rugeyo-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
169	7	r_bi_168_bubanza_rushiha_fosa3_f9a4b2	BI-168-Bubanza-Rushiha-FOSA3	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
170	8	r_bi_169_mpanda_amahoro_de_kag_fosa2_7c8fa2	BI-169-Mpanda-Amahoro De Kag-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
171	9	r_bi_170_mpanda_butanuka_fosa3_271c87	BI-170-Mpanda-Butanuka-FOSA3	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
172	10	r_bi_171_mpanda_murengeza_fosa2_809eb1	BI-171-Mpanda-Murengeza-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
173	11	r_bi_172_mpanda_kirengane_fosa1_db62e5	BI-172-Mpanda-Kirengane-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
174	12	r_bi_174_mpanda_ruce_fosa2_c4e958	BI-174-Mpanda-Ruce -FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
175	73	r_bi_175_bukinanyana_kabere_fosa2_bed130	BI-175-Bukinanyana-Kabere-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
176	129	r_bi_175_nyarusange_bukoroii_ec1_5be5cc	BI-175-Nyarusange-Bukoroii-EC1	C	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
177	74	r_bi_176_bukinanyana_gahabura_fosa2_a35593	BI-176-Bukinanyana-Gahabura-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
178	75	r_bi_177_bukinanyana_kiruhura_fosa1_1ca111	BI-177-Bukinanyana-Kiruhura-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
179	130	r_bi_177_nyarusange_gatwaro_es1_5749ce	BI-177-Nyarusange-Gatwaro-ES1	C	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
180	76	r_bi_179_bukinanyana_buhayira_fosa2_c76e8e	BI-179-Bukinanyana-Buhayira-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
181	77	r_bi_180_bukinanyana_buhindo_fosa2_f18860	BI-180-Bukinanyana-Buhindo-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
182	78	r_bi_181_bukinanyana_butega_fosa1_c530de	BI-181-Bukinanyana-Butega-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
183	79	r_bi_182_bukinanyana_buzirasazi_fosa1_897c2d	BI-182-Bukinanyana-Buzirasazi-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
184	131	r_bi_182_ryansoro_mahonda_es1_3dda45	BI-182-Ryansoro-Mahonda-ES1	C	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
185	80	r_bi_184_mabayi_busesa_fosa1_71d920	BI-184-Mabayi-Busesa-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
186	81	r_bi_185_mabayi_kibande_fosa1_3379ec	BI-185-Mabayi-Kibande-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
187	82	r_bi_186_mabayi_miremera_fosa1_89e208	BI-186-Mabayi-Miremera-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
188	83	r_bi_187_mabayi_muhungu_fosa1_ad01c1	BI-187-Mabayi-Muhungu-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
189	84	r_bi_190_mabayi_camakombe_fosa1_b0681d	BI-190-Mabayi-Camakombe-FOSA1	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
190	85	r_bi_192_mabayi_gifunzo_fosa1_8106ca	BI-192-Mabayi-Gifunzo-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
191	86	r_bi_193_mabayi_hc_ruziba_fosa3_634b38	BI-193-Mabayi-Hc Ruziba-FOSA3	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
192	87	r_bi_194_mabayi_kagurutsi_fosa1_a87982	BI-194-Mabayi-Kagurutsi-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
193	88	r_bi_195_mabayi_nyamakarabo_fosa2_151d4a	BI-195-Mabayi-Nyamakarabo-FOSA2	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
194	89	r_bi_196_mabayi_rubona_fosa2_4a6ab0	BI-196-Mabayi-Rubona-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
195	156	r_bi_197_gahombo_shurugumya_fosa4_84b782	BI-197-Gahombo-Shurugumya-FOSA4	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
196	158	r_bi_198_gahombo_kibaribari_fosa1_0b6a43	BI-198-Gahombo-Kibaribari-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
197	161	r_bi_199_kayanza_manga_fosa1_cf739c	BI-199-Kayanza-Manga-FOSA1	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
198	162	r_bi_200_kayanza_rugazi_fosa2_bda489	BI-200-Kayanza-Rugazi-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
199	163	r_bi_201_kayanza_ryamukona_fosa2_5fcc54	BI-201-Kayanza-Ryamukona-FOSA2	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
200	165	r_bi_204_musema_murambi_fosa1_d05bd4	BI-204-Musema-Murambi-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
201	166	r_bi_205_musema_busoro_fosa2_0a57d2	BI-205-Musema-Busoro-FOSA2	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
202	167	r_bi_206_musema_gihororo_fosa1_711441	BI-206-Musema-Gihororo-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
203	168	r_bi_207_musema_gikomero_fosa2_0ca9eb	BI-207-Musema-Gikomero-FOSA2	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
204	169	r_bi_208_musema_nyabitwe_fosa1_b322e7	BI-208-Musema-Nyabitwe-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
205	274	r_bi_210_buye_gatobo_fosa1_69596c	BI-210-Buye-Gatobo-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
206	275	r_bi_211_buye_sabunda_fosa2_0178e2	BI-211-Buye-Sabunda-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
207	276	r_bi_212_buye_buziragahama_fosa2_075808	BI-212-Buye-Buziragahama-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
208	277	r_bi_213_buye_kagozi_fosa2_dba0f3	BI-213-Buye-Kagozi-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
209	278	r_bi_215_buye_kagoma_fosa3_c734eb	BI-215-Buye-Kagoma-FOSA3	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
210	279	r_bi_216_buye_kinyovu_fosa2_b6e678	BI-216-Buye-Kinyovu-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
211	280	r_bi_217_buye_hc_nyamurenza_fosa3_e3a2b9	BI-217-Buye-Hc Nyamurenza-FOSA3	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
212	281	r_bi_218_kiremba_kibuye_fosa1_8d459a	BI-218-Kiremba-Kibuye-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
213	282	r_bi_219_kiremba_nyamarobe_fosa1_a964e8	BI-219-Kiremba-Nyamarobe-FOSA1	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
214	283	r_bi_220_kiremba_hc_gakere_fosa3_e14916	BI-220-Kiremba-Hc Gakere-FOSA3	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
215	284	r_bi_221_kiremba_bisiga_fosa2_313893	BI-221-Kiremba-Bisiga-FOSA2	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
216	285	r_bi_222_kiremba_higiro_fosa1_f2ef4f	BI-222-Kiremba-Higiro-FOSA1	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
217	286	r_bi_223_kiremba_masama_fosa2_05a6f3	BI-223-Kiremba-Masama-FOSA2	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
218	287	r_bi_224_kiremba_ndihwe_fosa3_c2631a	BI-224-Kiremba-Ndihwe-FOSA3	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
219	288	r_bi_225_kiremba_nyamugari_fosa2_67df86	BI-225-Kiremba-Nyamugari-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
220	289	r_bi_226_kiremba_gasezerwa_fosa3_5e0e18	BI-226-Kiremba-Gasezerwa-FOSA3	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
221	290	r_bi_227_kiremba_gisha_fosa2_779810	BI-227-Kiremba-Gisha-FOSA2	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
222	291	r_bi_228_kiremba_kananira_fosa3_296a91	BI-228-Kiremba-Kananira-FOSA3	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
223	292	r_bi_229_kiremba_kigomero_fosa2_d2efdf	BI-229-Kiremba-Kigomero-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
224	293	r_bi_230_kiremba_nyagatovu_fosa2_249dfb	BI-230-Kiremba-Nyagatovu-FOSA2	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
225	294	r_bi_231_ngozi_bigera_fosa2_046fc8	BI-231-Ngozi-Bigera-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
226	295	r_bi_232_ngozi_kinyami_fosa1_2a7abc	BI-232-Ngozi-Kinyami-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
227	296	r_bi_233_ngozi_nyange_fosa1_25937a	BI-233-Ngozi-Nyange-FOSA1	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
228	297	r_bi_234_ngozi_gakeceri_fosa3_3e65f1	BI-234-Ngozi-Gakeceri-FOSA3	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
229	298	r_bi_235_ngozi_makaba_fosa1_dce934	BI-235-Ngozi-Makaba-FOSA1	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
230	299	r_bi_236_ngozi_mugomera_fosa2_3e76b4	BI-236-Ngozi-Mugomera-FOSA2	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
231	300	r_bi_237_ngozi_mwungere_fosa2_7a6e26	BI-237-Ngozi-Mwungere-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
232	301	r_bi_238_ngozi_shango_fosa2_a76ae6	BI-238-Ngozi-Shango -FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
233	302	r_bi_239_ngozi_mubanga2_fosa2_4616f9	BI-239-Ngozi-Mubanga2-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
234	303	r_bi_241_ngozi_ruyaga_fosa1_6126c5	BI-241-Ngozi-Ruyaga-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
235	304	r_bi_242_ngozi_taba1_fosa1_355295	BI-242-Ngozi-Taba1-FOSA1	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
236	305	r_bi_243_ngozi_hc_mubanga1_fosa2_fbbc23	BI-243-Ngozi-Hc Mubanga1-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
237	33	r_bi_244_bururi_bamba_fosa2_c35c73	BI-244-Bururi-Bamba-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
238	34	r_bi_245_bururi_gahago_fosa2_ceef7e	BI-245-Bururi-Gahago-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
239	35	r_bi_247_bururi_kajabure_fosa2_a49fe2	BI-247-Bururi-Kajabure-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
240	36	r_bi_248_bururi_mubuga_fosa4_d2670d	BI-248-Bururi-Mubuga-FOSA4	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
241	37	r_bi_249_bururi_ndagano_fosa2_78a121	BI-249-Bururi-Ndagano-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
242	38	r_bi_250_bururi_nyagatovu_fosa2_92d899	BI-250-Bururi-Nyagatovu-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
243	39	r_bi_251_bururi_nyantobo_fosa2_ca2109	BI-251-Bururi-Nyantobo-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
244	40	r_bi_252_bururi_nyavyamo_fosa2_a2811d	BI-252-Bururi-Nyavyamo-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
245	41	r_bi_253_bururi_bugeni_fosa1_ac41c2	BI-253-Bururi-Bugeni-FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
246	42	r_bi_255_bururi_gitsiro_fosa2_1112c6	BI-255-Bururi-Gitsiro-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
247	43	r_bi_257_bururi_rweza_fosa3_f06b33	BI-257-Bururi-Rweza-FOSA3	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
248	170	r_bi_257_ntega_kanabugiri_es1_615c94	BI-257-Ntega-Kanabugiri-ES1	C	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
249	44	r_bi_258_matana_bihanga_fosa2_037257	BI-258-Matana-Bihanga -FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
250	45	r_bi_260_matana_nyagihotora_fosa3_d6a3e1	BI-260-Matana-Nyagihotora-FOSA3	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
251	47	r_bi_262_matana_kibezi_fosa2_a3026e	BI-262-Matana-Kibezi-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
252	48	r_bi_263_rutovu_bigomogomo_fosa2_27b12d	BI-263-Rutovu-Bigomogomo-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
253	49	r_bi_264_rutovu_condi_fosa1_4ff41e	BI-264-Rutovu-Condi-FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
254	50	r_bi_265_rutovu_kivubo_fosa1_b5b399	BI-265-Rutovu-Kivubo-FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
255	51	r_bi_266_rutovu_muhweza_fosa3_cdea9f	BI-266-Rutovu-Muhweza-FOSA3	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
256	52	r_bi_267_rutovu_ruhando_fosa2_efba4f	BI-267-Rutovu-Ruhando-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
257	53	r_bi_268_rutovu_horezo_fosa2_0da50c	BI-268-Rutovu-Horezo-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
258	54	r_bi_269_rutovu_kiruri_fosa2_dcfe90	BI-269-Rutovu-Kiruri-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
259	55	r_bi_270_rutovu_muheka_fosa1_55705c	BI-270-Rutovu-Muheka -FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
260	56	r_bi_271_rutovu_ndago_fosa2_08559f	BI-271-Rutovu-Ndago-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
261	97	r_bi_272_gitega_bukinga_fosa1_dd1bbd	BI-272-Gitega-Bukinga -FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
262	98	r_bi_273_gitega_gasunu_fosa4_3a7a6c	BI-273-Gitega-Gasunu-FOSA4	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
263	99	r_bi_274_gitega_muremera_fosa2_2dbcf2	BI-274-Gitega-Muremera -FOSA2	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
264	101	r_bi_275_gitega_mukanda_fosa1_fcc408	BI-275-Gitega-Mukanda-FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
265	102	r_bi_277_gitega_ceru_fosa3_f71059	BI-277-Gitega-Ceru-FOSA3	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
266	104	r_bi_279_kibuye_bukwavu_fosa2_b22478	BI-279-Kibuye-Bukwavu-FOSA2	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
267	105	r_bi_280_kibuye_bunyuka_fosa2_185449	BI-280-Kibuye-Bunyuka-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
268	106	r_bi_281_kibuye_rukoki_fosa2_11fb63	BI-281-Kibuye-Rukoki-FOSA2	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
269	107	r_bi_282_kibuye_buraza_fosa4_48f301	BI-282-Kibuye-Buraza-FOSA4	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
270	108	r_bi_283_kibuye_buriza_fosa2_42a3de	BI-283-Kibuye-Buriza-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
271	109	r_bi_285_kibuye_nyarunazi_fosa2_8338f8	BI-285-Kibuye-Nyarunazi-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
272	110	r_bi_286_kibuye_buhoro_fosa1_0a1643	BI-286-Kibuye-Buhoro-FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
273	111	r_bi_287_kibuye_gisikara_fosa2_797a2a	BI-287-Kibuye-Gisikara-FOSA2	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
274	112	r_bi_288_kibuye_ruhanza_fosa2_663944	BI-288-Kibuye-Ruhanza -FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
275	113	r_bi_289_kibuye_karoba_fosa3_175f10	BI-289-Kibuye-Karoba-FOSA3	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
276	114	r_bi_290_kibuye_murenda_fosa2_18e2ad	BI-290-Kibuye-Murenda-FOSA2	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
277	115	r_bi_292_mutaho_busangana_fosa2_e08233	BI-292-Mutaho-Busangana-FOSA2	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
278	116	r_bi_293_mutaho_nyakeru_fosa4_4eb243	BI-293-Mutaho-Nyakeru-FOSA4	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
279	117	r_bi_295_mutaho_nyamagana_fosa2_695d5f	BI-295-Mutaho-Nyamagana-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
280	118	r_bi_296_mutaho_nzove_fosa2_106103	BI-296-Mutaho-Nzove-FOSA2	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
281	119	r_bi_298_ryasoro_mugaruro_fosa3_e13e13	BI-298-Ryasoro-Mugaruro-FOSA3	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
282	120	r_bi_299_ryasoro_nyabitanga_fosa2_138e04	BI-299-Ryasoro-Nyabitanga-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
283	121	r_bi_300_ryasoro_rurimbi_fosa2_b50437	BI-300-Ryasoro-Rurimbi-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
284	13	r_bi_301_bubanza_cimbizi_ec1_ecc9d6	BI-301-Bubanza-Cimbizi-EC1	C	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
285	122	r_bi_301_ryasoro_biziya_fosa2_2d78e4	BI-301-Ryasoro-Biziya-FOSA2	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
286	123	r_bi_302_ryasoro_bukoro_fosa2_f2e699	BI-302-Ryasoro-Bukoro-FOSA2	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
287	124	r_bi_303_ryasoro_murambi_fosa1_2834bd	BI-303-Ryasoro-Murambi-FOSA1	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
288	125	r_bi_304_ryasoro_mpunge_fosa3_41218a	BI-304-Ryasoro-Mpunge -FOSA3	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
289	126	r_bi_305_ryasoro_nyakarambo_fosa2_eb0a51	BI-305-Ryasoro-Nyakarambo-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
290	127	r_bi_308_ryasoro_ryansoro_fosa2_ec81fa	BI-308-Ryasoro-Ryansoro-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
291	256	r_bi_309_fota_gitara_fosa1_d1f5db	BI-309-Fota-Gitara-FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
292	257	r_bi_310_fota_kibimba_fosa2_9306a7	BI-310-Fota-Kibimba-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
293	258	r_bi_311_fota_buziracanda_fosa2_7b5837	BI-311-Fota-Buziracanda-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
294	259	r_bi_312_fota_ndava_fosa3_e4c03a	BI-312-Fota-Ndava-FOSA3	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
295	260	r_bi_313_fota_nyabisaka_fosa2_872b96	BI-313-Fota-Nyabisaka-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
296	261	r_bi_314_fota_murambi_fosa2_e53ff4	BI-314-Fota-Murambi-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
297	262	r_bi_316_fota_rwintare_fosa3_eb51c1	BI-316-Fota-Rwintare-FOSA3	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
298	14	r_bi_316_gihanga_kagwema_ii_ec1_10304e	BI-316-Gihanga-Kagwema II- EC1	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
299	263	r_bi_317_fota_yanza_fosa1_f63baf	BI-317-Fota-Yanza-FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
300	264	r_bi_318_kibumbu_buburu_fosa1_f2d2de	BI-318-Kibumbu-Buburu-FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
301	265	r_bi_319_kibumbu_rorero_fosa1_368402	BI-319-Kibumbu-Rorero-FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
302	266	r_bi_320_kibumbu_gatwe_fosa1_e0ea4f	BI-320-Kibumbu-Gatwe-FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
303	267	r_bi_321_kibumbu_kinyonzo_fosa2_b7e8d8	BI-321-Kibumbu-Kinyonzo-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
304	268	r_bi_322_kibumbu_rutyazo_fosa1_b2244e	BI-322-Kibumbu-Rutyazo-FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
305	269	r_bi_323_kibumbu_centre_medical_fosa2_f3c2c4	BI-323-Kibumbu-Centre Médical-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
306	270	r_bi_324_kibumbu_kibungere_fosa1_13a9d7	BI-324-Kibumbu-Kibungere-FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
307	271	r_bi_325_kibumbu_kirambi_fosa3_1d5214	BI-325-Kibumbu-Kirambi-FOSA3	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
308	15	r_bi_325_musigati_rugeyo_ec1_7df354	BI-325-Musigati-Rugeyo-EC1	C	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
309	272	r_bi_326_kibumbu_munago_fosa2_ca6373	BI-326-Kibumbu-Munago-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
310	273	r_bi_327_kibumbu_nyakaraye_fosa2_fb4e8f	BI-327-Kibumbu-Nyakaraye-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
311	157	r_bi_329_gahombo_kanyankuru_fosa2_40d028	BI-329-Gahombo-Kanyankuru-FOSA2	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
312	159	r_bi_330_kayanza_mugoyi_fosa1_b6f349	BI-330-Kayanza-Mugoyi-FOSA1	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
313	160	r_bi_331_kayanza_musonge_fosa1_734f27	BI-331-Kayanza-Musonge-FOSA1	B	S23	1	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
314	46	r_bi_334_matana_ruzira_fosa2_62c238	BI-334-Matana-Ruzira-FOSA2	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
315	100	r_bi_335_gitega_pss_kiriba_fosa1_8510ac	BI-335-Gitega-Pss Kiriba-FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
316	96	r_bi_336_gitega_pss_mutobo_fosa1_d05f06	BI-336-Gitega-Pss Mutobo-FOSA1	B	S23	2	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
317	164	r_bi_337_musema_munyinya_fosa1_b5dc32	BI-337-Musema-Munyinya-FOSA1	B	S23	1	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
318	103	r_bi_338_gitega_rubamvyi_fosa1_97a031	BI-338-Gitega-Rubamvyi-FOSA1	B	S23	2	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
319	28	r_bi_339_kabezi_mutumba_hc_fosa5_8f5bd1	BI-339-Kabezi-Mutumba - Hc-FOSA5	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
320	348	r_bi_348_butezi_biyogwa_fosa2_37ad34	BI-348-Butezi-Biyogwa-FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
321	352	r_bi_349_butezi_burenza_fosa4_06d073	BI-349-Butezi-Burenza-FOSA4	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
322	349	r_bi_350_butezi_gakonko_fosa1_b190e8	BI-350-Butezi-Gakonko-FOSA1	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
323	350	r_bi_351_butezi_mugege_fosa2_14480a	BI-351-Butezi-Mugege-FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
324	351	r_bi_352_butezi_rugongo_fosa2_2ffd9a	BI-352-Butezi-Rugongo-FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
325	353	r_bi_353_butezi_kwisumo_fosa3_bafd4f	BI-353-Butezi-Kwisumo-FOSA3	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
326	355	r_bi_354_gisuru_kabuyenge_fosa3_9fe96e	BI-354-Gisuru-Kabuyenge-FOSA3	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
327	356	r_bi_355_gisuru_kingoro_fosa2_1ce090	BI-355-Gisuru-Kingoro-FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
328	359	r_bi_356_gisuru_nyabigozi_fosa2_3badbb	BI-356-Gisuru-Nyabigozi-FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
329	360	r_bi_357_gisuru_nyabitare_fosa3_a951f3	BI-357-Gisuru-Nyabitare-FOSA3	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
330	357	r_bi_358_gisuru_ruyaga_fosa2_e5439e	BI-358-Gisuru-Ruyaga-FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
331	358	r_bi_359_gisuru_yogero_fosa2_6acbfd	BI-359-Gisuru-Yogero-FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
332	361	r_bi_360_kinyinya_kabanga_fosa3_0b0586	BI-360-Kinyinya-Kabanga-FOSA3	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
333	363	r_bi_361_kinyinya_mayanza_fosa2_6f7d8c	BI-361-Kinyinya-Mayanza-FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
334	16	r_bi_361_rugazi_kirengane_es1_927a28	BI-361-Rugazi-Kirengane-ES1	C	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
335	364	r_bi_362_kinyinya_musumba_fosa3_9e8b55	BI-362-Kinyinya-Musumba-FOSA3	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
336	17	r_bi_362_rugazi_mabuye_ec1_1802cd	BI-362-Rugazi-Mabuye-EC1	C	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
337	365	r_bi_363_kinyinya_nyaruganda_fosa2_837c92	BI-363-Kinyinya-Nyaruganda-FOSA2	B	MPS	3	3	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
338	18	r_bi_363_rugazi_manege_es1_a220f5	BI-363-Rugazi-Manege-ES1	C	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
339	366	r_bi_364_ruyigi_kirambi_fosa_2_5c0a05	BI-364-Ruyigi-Kirambi-FOSA 2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
340	19	r_bi_365_rugazi_nyagatobe_i_ec1_e00875	BI-365-Rugazi-Nyagatobe I -EC1	C	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
341	367	r_bi_365_ruyigi_mubavu_fosa2_4c05a8	BI-365-Ruyigi-Mubavu-FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
342	20	r_bi_366_rugazi_nyunzwe_es1_dc934e	BI-366-Rugazi-Nyunzwe-ES1	C	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
343	368	r_bi_367_ruyigi_buruhukiro_fosa2_ce46d7	BI-367-Ruyigi-Buruhukiro-FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
344	369	r_bi_368_ruyigi_dutwe_fosa_3_ecfe18	BI-368-RUYIGI-Dutwe-FOSA 3	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
345	370	r_bi_369_ruyigi_kigamba_fosa_2_bfbaaa	BI-369-Ruyigi-Kigamba-FOSA 2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
346	371	r_bi_370_ruyigi_nyagutoha_fosa_2_2aff3b	BI-370-Ruyigi-NYAGUTOHA-FOSA 2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
347	354	r_bi_371_gisuru_kabingo_fosa3_e29254	BI-371-Gisuru-Kabingo-FOSA3	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
348	362	r_bi_372_kinyinya_karindo_fosa2_479b02	BI-372-Kinyinya-Karindo-FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
349	57	r_bi_373_cankuzo_gatungurwe_fosa3_e1de7b	BI-373-Cankuzo-Gatungurwe -FOSA3	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
350	58	r_bi_374_cankuzo_minyare_fosa3_363fa5	BI-374-Cankuzo-Minyare -FOSA3	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
351	59	r_bi_375_cankuzo_musenyi_fosa1_9bc096	BI-375-Cankuzo-Musenyi -FOSA1	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
352	60	r_bi_376_cankuzo_cendajuru_fosa2_10c3dd	BI-376-Cankuzo-Cendajuru-FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
353	61	r_bi_377_cankuzo_gashigwe_fosa3_913acc	BI-377-Cankuzo-Gashigwe -FOSA3	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
354	62	r_bi_378_cankuzo_misugi_fosa3_54be43	BI-378-Cankuzo-Misugi -FOSA3	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
355	63	r_bi_379_cankuzo_nyamugari_fosa2_681530	BI-379-Cankuzo-Nyamugari-FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
356	64	r_bi_380_cankuzo_gitanga_fosa3_95338a	BI-380-Cankuzo-Gitanga -FOSA3	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
357	65	r_bi_381_cankuzo_humure_fosa2_3d112b	BI-381-Cankuzo-Humure -FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
358	66	r_bi_383_cankuzo_rujungu_fosa1_70b251	BI-383-Cankuzo-Rujungu-FOSA1	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
359	67	r_bi_384_cankuzo_shinge_fosa2_d17dc5	BI-384-Cankuzo-Shinge -FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
360	93	r_bi_385_bukinanyana_bugarama_es1_fe3d97	BI-385-Bukinanyana- Bugarama-ES1	C	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
361	68	r_bi_386_murore_gitwenge_fosa3_aaa8b0	BI-386-Murore-Gitwenge -FOSA3	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
362	69	r_bi_388_murore_murago_fosa2_0be24a	BI-388-Murore-Murago -FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
363	70	r_bi_389_murore_rusigabangazi_fosa3_c9abb0	BI-389-Murore-Rusigabangazi -FOSA3	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
364	71	r_bi_390_murore_gishungo_fosa3_2876f0	BI-390-Murore-Gishungo-FOSA3	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
365	72	r_bi_392_murore_rusagamba_fosa2_c245b2	BI-392-Murore-Rusagamba -FOSA2	B	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
366	94	r_bi_395_bukinanyana_jabwe_es1_8b7861	BI-395-Bukinanyana-Jabwe-ES1	C	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
367	95	r_bi_409_bukinanyana_runege_es1_7d75e7	BI-409-Bukinanyana-Runege-ES1	C	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
368	90	r_bi_448_buganda_mbubi_es1_8f0d70	BI-448-Buganda-Mbubi -ES1	C	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
369	91	r_bi_449_buganda_murambi_es1_56d6c4	BI-449-Buganda-Murambi -ES1	C	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
370	92	r_bi_451_buganda_ruhagarika_es1_edcf59	BI-451-Buganda-Ruhagarika -ES1	C	MPS	3	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
371	206	r_bi_89h_giteranyi_ruzo_home_fosa2_eefe45	BI-89h-Giteranyi-Ruzo Home-FOSA2	A	S23	all	2	t	2026-09-29 14:53:30.422991+00	2026-09-29 14:53:30.422991+00
\.


--
-- TOC entry 5156 (class 0 OID 69439)
-- Dependencies: 774
-- Data for Name: site_status; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.site_status (id, description) FROM stdin;
1	Planifié
2	Étudié
3	Assigné
4	Installé
5	Validé
6	Opérationnel
7	Suspendu
8	Désaffecté
\.


--
-- TOC entry 5158 (class 0 OID 69445)
-- Dependencies: 776
-- Data for Name: site_type; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.site_type (id, description) FROM stdin;
1	Point focal
\.


--
-- TOC entry 5160 (class 0 OID 69451)
-- Dependencies: 778
-- Data for Name: sites; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.sites (id, project_id, code_site, nom_site, type_site_id, province_id, commune_id, zone_id, colline_id, latitude, longitude, source_energie_id, responsable_site, responsable_tel, nombre_utilisateurs_estimes, statut_id, date_creation, date_modification, installation_id, phase, entreprise, lot, option, district_sanitaire_id, nom_centre_sante, district_sanitaire) FROM stdin;
1	3	BI-001	BI-001-Nyabikere-Kibuye-FOSA2	1	7	54	\N	\N	-3.1481000	30.2400000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
2	3	BI-003	BI-003-Nyabikere-Gasera-FOSA2	1	7	54	\N	\N	-3.1593000	30.2062000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
3	3	BI-004	BI-004-Nyabikere-Gisimbawaga-FOSA2	1	7	54	\N	\N	-3.1784000	30.2202000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
4	3	BI-005	BI-005-Nyabikere-Sagara-FOSA2	1	7	54	\N	\N	-3.2359000	30.2290000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
5	3	BI-006	BI-006-Nyabikere-Mazita-FOSA2	1	7	55	\N	\N	-3.2113000	30.1681000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
6	3	BI-007	BI-007-Nyabikere-Rugwiza-FOSA2	1	7	55	\N	\N	-3.2050000	30.1342000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
7	3	BI-008	BI-008-Nyabikere-Nyarunazi-FOSA4	1	7	55	\N	\N	-3.3055000	30.1453000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
8	3	BI-009	BI-009-Nyabikere-Kivoga-FOSA2	1	7	53	\N	\N	-3.1523000	29.9399000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
9	3	BI-010	BI-010-Nyabikere-Ruganira-FOSA2	1	7	53	\N	\N	-3.1560000	29.9056000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
10	3	BI-011	BI-011-Nyabikere-Rusamaza-FOSA2	1	7	53	\N	\N	-3.1724000	30.0187000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
11	3	BI-012	BI-012-Nyabikere-Mugogo-FOSA4	1	7	53	\N	\N	-3.0700800	29.9651000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
12	3	BI-013	BI-013-Nyabikere-Gikombe-FOSA2	1	7	56	\N	\N	-3.2455000	30.0872000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
13	3	BI-014	BI-014-Nyabikere-Nyarurambi-FOSA2	1	7	56	\N	\N	-3.3359000	30.0717000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
14	3	BI-016	BI-016-Buhiga-Ntunda-FOSA2	1	7	52	\N	\N	-2.9926000	30.1236000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
15	3	BI-018	BI-018-Buhiga-Nyakabugu-FOSA3	1	7	52	\N	\N	-3.0388000	30.1093000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
16	3	BI-019	BI-019-Buhiga-Rudaraza-FOSA2	1	7	51	\N	\N	-3.0662000	30.2105000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
17	3	BI-020	BI-020-Buhiga-Rukamba-FOSA2	1	7	51	\N	\N	-3.1571000	30.1093000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
18	3	BI-021	BI-021-Buhiga-Kanyange-FOSA2	1	7	51	\N	\N	-3.1185000	30.2243000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
19	3	BI-022	BI-022-Buhiga-Rutonganikwa-FOSA4	1	7	51	\N	\N	-3.0129000	30.2391000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
20	3	BI-023	BI-023-Buhiga-Masabo-FOSA2	1	7	50	\N	\N	-3.1493000	30.0743000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
21	3	BI-024	BI-024-Buhiga-Bihemba-FOSA2	1	7	50	\N	\N	-3.0926000	30.0259000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
22	3	BI-025	BI-025-Buhiga-Buhindye-FOSA2	1	7	50	\N	\N	-3.0397000	30.0178000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
23	3	BI-026	BI-026-Buhiga-Kiranda-FOSA2	1	7	50	\N	\N	-3.0564000	30.1213000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
24	3	BI-027	BI-027-Buhiga-Rugazi-FOSA4	1	7	50	\N	\N	-3.0176000	30.0450000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
25	3	BI-030	BI-030-Nyanza Lac-Gishiha-FOSA2	1	10	70	\N	\N	-4.1074000	29.7116000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
26	3	BI-033	BI-033-Nyanza Lac-Gikuzi-FOSA4	1	10	70	\N	\N	-4.1369000	29.7117000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
27	3	BI-034	BI-034-Nyanza Lac-Gitara-FOSA2	1	10	68	\N	\N	-4.3501000	29.7928000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
28	3	BI-035	BI-035-Nyanza Lac-Musenyi-FOSA3	1	10	68	\N	\N	-4.3612000	29.7677000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
29	3	BI-037	BI-037-Nyanza Lac-Nyabutare-FOSA2	1	10	69	\N	\N	-4.3185000	29.6440000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
30	3	BI-038	BI-038-Nyanza Lac-Ruvumera-FOSA1	1	10	69	\N	\N	-4.2590000	29.6557000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
31	3	BI-045	BI-045-Makamba-Kivoga-FOSA2	1	10	66	\N	\N	-4.3164000	29.8691000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
32	3	BI-046	BI-046-Makamba-Migongo-FOSA2	1	10	66	\N	\N	-4.2101000	29.8802000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
33	3	BI-047	BI-047-Makamba-Kiyange-FOSA2	1	10	66	\N	\N	-4.2148000	29.9168000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
34	3	BI-048	BI-048-Makamba-Ps Jimbi-FOSA2	1	10	66	\N	\N	-4.2735000	29.8512000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
35	3	BI-049	BI-049-Makamba-Bukeye I-FOSA4	1	10	66	\N	\N	-4.2987000	29.9125000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
36	3	BI-050	BI-050-Makamba-Muhama-FOSA2	1	10	65	\N	\N	-4.1895000	29.9612000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
37	3	BI-051	BI-051-Makamba-Mayange-FOSA3	1	10	65	\N	\N	-4.2515000	30.0088000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
38	3	BI-052	BI-052-Makamba-Dunga-FOSA2	1	10	65	\N	\N	-4.1763000	29.9302000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
39	3	BI-053	BI-053-Makamba-Nyantakara-FOSA2	1	10	65	\N	\N	-4.1820000	30.0130000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
40	3	BI-054	BI-054-Makamba-Hc Mugeni-FOSA3	1	10	65	\N	\N	-4.1175000	30.0554000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
41	3	BI-055	BI-055-Makamba-Gisenyi-FOSA2	1	10	67	\N	\N	-4.1663000	29.7813000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
42	3	BI-056	BI-056-Makamba-Canda-FOSA2	1	10	67	\N	\N	-4.2003000	29.8514000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
43	3	BI-057	BI-057-Makamba-Muresi-FOSA2	1	10	67	\N	\N	-4.1143000	29.7804000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
44	3	BI-058	BI-058-Muyinga-Cumba-FOSA2	1	11	87	\N	\N	-2.9199000	30.3081000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
45	3	BI-060	BI-060-Muyinga-Gatongati-FOSA2	1	11	87	\N	\N	-2.7514000	30.3811000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
46	3	BI-061	BI-061-Muyinga-Kayenzi-FOSA2	1	11	87	\N	\N	-2.8959000	30.3560000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
47	3	BI-062	BI-062-Muyinga-Kibongera-FOSA2	1	11	87	\N	\N	-2.8682000	30.3784000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
48	3	BI-063	BI-063-Muyinga-Kiringanire-FOSA2	1	11	87	\N	\N	-2.9409000	30.2757000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
49	3	BI-064	BI-064-Muyinga-Munagano-FOSA2	1	11	87	\N	\N	-2.7866000	30.3949000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
50	3	BI-065	BI-065-Muyinga-Murama-FOSA2	1	11	87	\N	\N	-2.6968000	30.4725000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
51	3	BI-066	BI-066-Muyinga-Kinazi-FOSA4	1	11	87	\N	\N	-2.7021000	30.4067000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
52	3	BI-067	BI-067-Muyinga-Gitaramuka-FOSA2	1	11	75	\N	\N	-2.9227000	30.3994000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
53	3	BI-068	BI-068-Muyinga-Kara-FOSA2	1	11	75	\N	\N	-2.9790000	30.2903000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
54	3	BI-069	BI-069-Muyinga-Kibimba-FOSA2	1	11	75	\N	\N	-3.0265000	30.3602000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
55	3	BI-070	BI-070-Muyinga-Nyaruhengeri-FOSA2	1	11	75	\N	\N	-3.0566000	30.3511000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
56	3	BI-071	BI-071-Muyinga-Nyarunazi-FOSA2	1	11	75	\N	\N	-2.9997000	30.3774000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
57	3	BI-072	BI-072-Muyinga-Rugongo-FOSA2	1	11	75	\N	\N	-2.9978000	30.3218000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
58	3	BI-073	BI-073-Muyinga-Muramba-FOSA4	1	11	75	\N	\N	-2.9865000	30.3533000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
59	3	BI-074	BI-074-Muyinga-Bonero-FOSA2	1	11	83	\N	\N	-3.0437000	30.3126000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
60	3	BI-075	BI-075-Muyinga-Kiyanza-FOSA2	1	11	83	\N	\N	-3.0908000	30.3369000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
61	3	BI-076	BI-076-Muyinga-Rugabano-FOSA2	1	11	83	\N	\N	-3.0871000	30.2738000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
62	3	BI-077	BI-077-Muyinga-Mwakiro-FOSA3	1	11	83	\N	\N	-3.1298000	30.2895000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
63	3	BI-078	BI-078-Giteranyi-Rwamfu-FOSA2	1	11	73	\N	\N	-2.7379000	30.3616000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
64	3	BI-079	BI-079-Giteranyi-Buhorana-FOSA2	1	11	73	\N	\N	-2.6375000	30.3554000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
65	3	BI-080	BI-080-Giteranyi-Butihinda-FOSA2	1	11	73	\N	\N	-2.7614000	30.3168000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
66	3	BI-081	BI-081-Giteranyi-Cagizo-FOSA3	1	11	73	\N	\N	-2.6611000	30.3099000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
67	3	BI-083	BI-083-Giteranyi-Rabiro-FOSA3	1	11	73	\N	\N	-2.6418000	30.3958000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
68	3	BI-087	BI-087-Giteranyi-Mugano-FOSA1	1	11	37	\N	\N	-2.5877000	30.4331000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
69	3	BI-088	BI-088-Giteranyi-Kidasha-FOSA2	1	11	37	\N	\N	-2.4080000	30.4207000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
70	3	BI-089	BI-089-Giteranyi-Ruzo-FOSA3	1	11	37	\N	\N	-2.3970000	30.4393000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
71	3	BI-093	BI-093-Giteranyi-Giteranyi-FOSA4	1	11	37	\N	\N	-2.4813000	30.4636000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
72	3	BI-094	BI-094-Gashoho-Mirwa-FOSA2	1	11	59	\N	\N	-2.6807000	30.2506000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
73	3	BI-095	BI-095-Gashoho-Musama-FOSA2	1	11	59	\N	\N	-2.7074000	30.2247000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
74	3	BI-096	BI-096-Gashoho-Bonero-FOSA2	1	11	59	\N	\N	-2.7593000	30.1995000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
75	3	BI-097	BI-097-Gashoho-Gisabazuba-FOSA2	1	11	59	\N	\N	-2.7632000	30.1324000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
76	3	BI-098	BI-098-Gashoho-Hc Nyagatovu-FOSA4	1	11	59	\N	\N	-2.7499000	30.1771000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
77	3	BI-099	BI-099-Gashoho-Nyungu-FOSA2	1	11	34	\N	\N	-2.8121000	30.2483000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
78	3	BI-100	BI-100-Gashoho-Karama-FOSA1	1	11	34	\N	\N	-2.7997000	30.2239000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
79	3	BI-101	BI-101-Gashoho-Buzibira-FOSA2	1	11	34	\N	\N	-2.8221000	30.3045000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
80	3	BI-104	BI-104-Bugarama-Cashi-FOSA2	1	14	105	\N	\N	-3.6788000	29.3298000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
81	3	BI-105	BI-105-Bugarama-Ruteme-FOSA1	1	14	105	\N	\N	-3.6934000	29.4800000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
82	3	BI-107	BI-107-Bugarama-Maramvya-FOSA1	1	14	106	\N	\N	-3.7375000	29.4681000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
83	3	BI-108	BI-108-Bugarama-Mariza-FOSA1	1	14	106	\N	\N	-3.7667000	29.4243000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
84	3	BI-110	BI-110-Bugarama-Ruhora-FOSA2	1	14	106	\N	\N	-3.8201000	29.5055000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
85	3	BI-111	BI-111-Bugarama-Muyange-FOSA4	1	14	106	\N	\N	-3.8222000	29.4771000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
86	3	BI-113	BI-113-Bugarama-Rutongo-FOSA2	1	14	107	\N	\N	-3.6379000	29.4560000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
87	3	BI-114	BI-114-Bugarama-Mubanga-FOSA2	1	14	107	\N	\N	-3.6413000	29.3692000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
88	3	BI-115	BI-115-Bugarama-Muhuta-FOSA4	1	14	107	\N	\N	-3.6158000	29.3932000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
89	3	BI-117	BI-117-Rumonge-Nyagasaka-FOSA2	1	14	109	\N	\N	-3.9673000	29.5333000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
90	3	BI-119	BI-119-Rumonge-Mitonto-FOSA2	1	14	109	\N	\N	-3.9451000	29.4486000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
91	3	BI-122	BI-122-Rumonge-Muhuzu-FOSA2	1	14	109	\N	\N	-3.6433300	29.8369000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
92	3	BI-125	BI-125-Rumonge-Kigongo-FOSA1	1	14	108	\N	\N	-3.8778000	29.5591000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
93	3	BI-126	BI-126-Rumonge-Kinama-FOSA2	1	14	108	\N	\N	-3.9395000	29.4779000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
94	3	BI-127	BI-127-Rumonge-Mudende-FOSA2	1	14	108	\N	\N	-3.8857500	29.5173800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
95	3	BI-128	BI-128-Rumonge-Kivoga-FOSA2	1	14	108	\N	\N	-3.8160000	29.4868000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
96	3	BI-129	BI-129-Rumonge-Kizuga-FOSA4	1	14	108	\N	\N	-3.7619000	29.5452000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
97	3	BI-130	BI-130-Rumonge-Sebeyi-FOSA2	1	14	108	\N	\N	-3.8670000	29.5151000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
98	3	BI-131	BI-131-Gihofi-Kabanga-FOSA2	1	15	110	\N	\N	-4.0362000	30.0825000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
99	3	BI-132	BI-132-Gihofi-Butare-FOSA2	1	15	110	\N	\N	-3.9967000	29.9871000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
100	3	BI-133	BI-133-Gihofi-Bugiga-FOSA2	1	15	110	\N	\N	-3.9865000	30.0296000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
101	3	BI-134	BI-134-Gihofi-Ruranga-FOSA4	1	15	110	\N	\N	-4.0261000	30.0178000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
102	3	BI-135	BI-135-Gihofi-Nyembuye-FOSA2	1	15	111	\N	\N	-9.9542000	30.0874000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
103	3	BI-136	BI-136-Gihofi-Ngomante-FOSA2	1	15	111	\N	\N	-3.7488000	30.3667000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
104	3	BI-137	BI-137-Gihofi-Giharo-FOSA2	1	15	111	\N	\N	-3.7813000	30.2285000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
105	3	BI-138	BI-138-Gihofi-Muhafu-FOSA2	1	15	111	\N	\N	-3.9399000	30.1740000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
106	3	BI-139	BI-139-Gihofi-Butezi-FOSA4	1	15	111	\N	\N	-3.8542000	30.2178000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
107	3	BI-140	BI-140-Gihofi-Nyakuguma-FOSA1	1	15	112	\N	\N	-4.0046000	29.8681000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
108	3	BI-141	BI-141-Gihofi-Gakwende-FOSA1	1	15	112	\N	\N	-3.9590000	29.8729000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
109	3	BI-142	BI-142-Gihofi-Nyabikenke-FOSA1	1	15	112	\N	\N	-3.9297000	29.9053000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
110	3	BI-143	BI-143-Rutana-Gasakuza-FOSA2	1	15	114	\N	\N	-3.8260000	30.0286000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
111	3	BI-144	BI-144-Rutana-Nyamure-FOSA2	1	15	114	\N	\N	-3.8023000	29.9743000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
112	3	BI-145	BI-145-Rutana-Museno-FOSA2	1	15	114	\N	\N	-3.9421000	29.9539000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
113	3	BI-146	BI-146-Rutana-Hc Rushungura-FOSA3	1	15	114	\N	\N	-3.9047000	30.0199000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
114	3	BI-147	BI-147-Rutana-Musongati-FOSA3	1	15	113	\N	\N	-3.7274000	30.1013000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
115	3	BI-148	BI-148-Rutana-Gatakazi-FOSA2	1	15	113	\N	\N	-3.6574000	30.1062000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
116	3	BI-149	BI-149-Rutana-Rusunu-FOSA2	1	15	113	\N	\N	-3.6851000	30.1433000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
117	3	BI-150	BI-150-Isare-Rukaramu-FOSA2	1	2	12	\N	\N	-3.3052000	29.3114000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
118	3	BI-151	BI-151-Isare-Kirekura-FOSA2	1	2	12	\N	\N	-3.2643000	29.4170000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
119	3	BI-152	BI-152-Isare-Gahabwa-FOSA2	1	2	\N	\N	\N	-3.3518000	29.4123000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
120	3	BI-153	BI-153-Isare-Ruhinga-FOSA2	1	2	10	\N	\N	-3.3547000	29.5253000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
121	3	BI-154	BI-154-Isare-Hc Muberure-FOSA3	1	2	10	\N	\N	-3.3216000	29.4435000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
122	3	BI-155	BI-155-Isare-Matyazo-FOSA2	1	2	11	\N	\N	-3.3158000	29.4895000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
123	3	BI-156	BI-156-Kabezi-Kimina-FOSA3	1	2	13	\N	\N	-3.4984000	29.3693000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
124	3	BI-158	BI-158-Kabezi-Mukonko-FOSA2	1	2	14	\N	\N	-3.5287900	29.4250000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
125	3	BI-159	BI-159-Kabezi-Burima-FOSA1	1	2	14	\N	\N	-3.4889000	29.4084000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
126	3	BI-160	BI-160-Rwibaga-Nyabibondo-FOSA2	1	2	16	\N	\N	-3.4428000	29.4850000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
127	3	BI-161	BI-161-Rwibaga-Kankima-FOSA1	1	2	15	\N	\N	-3.4428000	29.4850000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
128	3	BI-339	BI-339-Kabezi-Mutumba - Hc-FOSA5	1	2	13	\N	\N	-3.5884000	29.3610000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
129	3	BI-89	BI-89h-Giteranyi-Ruzo Home-FOSA2	1	11	37	\N	\N	-2.3970000	30.4393000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
130	3	BI-162	BI-162-Bubanza-Ngara-FOSA2	1	1	1	\N	\N	-3.0174092	29.3492968	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
131	3	BI-163	BI-163-Bubanza-Buvyuko-FOSA2	1	1	1	\N	\N	-3.0595300	29.3473000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
132	3	BI-164	BI-164-Bubanza-Gitanga-FOSA2	1	1	1	\N	\N	-2.9809400	29.3616800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
133	3	BI-165	BI-165-Bubanza-Zina-FOSA2	1	1	1	\N	\N	-3.0412000	29.3130700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
134	3	BI-166	BI-166-Bubanza-Buhurika-FOSA2	1	1	2	\N	\N	-3.0877300	29.3930800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
135	3	BI-167	BI-167-Bubanza-Rugeyo-FOSA2	1	1	2	\N	\N	-2.5741500	29.2823900	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
136	3	BI-168	BI-168-Bubanza-Rushiha-FOSA3	1	1	2	\N	\N	-2.5746500	29.2722900	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
138	3	BI-170	BI-170-Mpanda-Butanuka-FOSA3	1	1	4	\N	\N	-3.1431800	29.4346600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
139	3	BI-171	BI-171-Mpanda-Murengeza-FOSA2	1	1	4	\N	\N	-3.2032715	29.3732723	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
140	3	BI-172	BI-172-Mpanda-Kirengane-FOSA1	1	1	5	\N	\N	-3.2051213	29.4330814	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
141	3	BI-174	BI-174-Mpanda-Ruce -FOSA2	1	1	5	\N	\N	-3.1701800	29.5024600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
142	3	BI-175	BI-175-Bukinanyana-Kabere-FOSA2	1	5	28	\N	\N	-2.8435800	29.2840600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
143	3	BI-176	BI-176-Bukinanyana-Gahabura-FOSA2	1	5	28	\N	\N	-2.8878800	29.2949200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
144	3	BI-177	BI-177-Bukinanyana-Kiruhura-FOSA1	1	5	28	\N	\N	-2.8745300	29.3893400	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
145	3	BI-179	BI-179-Bukinanyana-Buhayira-FOSA2	1	5	29	\N	\N	-2.7089100	29.2829000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
146	3	BI-180	BI-180-Bukinanyana-Buhindo-FOSA2	1	5	29	\N	\N	-2.8416700	29.1973900	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
147	3	BI-181	BI-181-Bukinanyana-Butega-FOSA1	1	5	29	\N	\N	-2.7049400	29.0557700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
148	3	BI-182	BI-182-Bukinanyana-Buzirasazi-FOSA1	1	5	29	\N	\N	-2.9611800	29.3333000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
149	3	BI-184	BI-184-Mabayi-Busesa-FOSA1	1	5	30	\N	\N	-2.7179903	29.1702581	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
150	3	BI-185	BI-185-Mabayi-Kibande-FOSA1	1	5	30	\N	\N	-2.7153900	29.2449700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
151	3	BI-186	BI-186-Mabayi-Miremera-FOSA1	1	5	30	\N	\N	-2.6383700	29.1962800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
152	3	BI-187	BI-187-Mabayi-Muhungu-FOSA1	1	5	30	\N	\N	-2.7801600	29.2516400	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
153	3	BI-190	BI-190-Mabayi-Camakombe-FOSA1	1	5	31	\N	\N	-2.7049400	29.0557700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
154	3	BI-192	BI-192-Mabayi-Gifunzo-FOSA1	1	5	31	\N	\N	-2.6588000	29.1275200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
155	3	BI-193	BI-193-Mabayi-Hc Ruziba-FOSA3	1	5	31	\N	\N	-2.7013500	29.1014200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
156	3	BI-194	BI-194-Mabayi-Kagurutsi-FOSA1	1	5	31	\N	\N	-2.6270100	29.1372700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
157	3	BI-195	BI-195-Mabayi-Nyamakarabo-FOSA2	1	5	31	\N	\N	-2.6571100	29.0885200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
158	3	BI-196	BI-196-Mabayi-Rubona-FOSA2	1	5	31	\N	\N	-2.6797700	29.1650200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
159	3	BI-197	BI-197-Gahombo-Shurugumya-FOSA4	1	8	57	\N	\N	-3.2042100	29.7072500	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
160	3	BI-198	BI-198-Gahombo-Kibaribari-FOSA1	1	8	58	\N	\N	-2.9770700	29.6839300	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
161	3	BI-199	BI-199-Kayanza-Manga-FOSA1	1	8	60	\N	\N	-2.8114900	29.6489000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
162	3	BI-200	BI-200-Kayanza-Rugazi-FOSA2	1	8	60	\N	\N	-2.8434800	29.4906100	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
163	3	BI-201	BI-201-Kayanza-Ryamukona-FOSA2	1	8	60	\N	\N	-2.8105900	29.6954300	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
164	3	BI-204	BI-204-Musema-Murambi-FOSA1	1	8	62	\N	\N	-3.1379200	29.6218000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
165	3	BI-205	BI-205-Musema-Busoro-FOSA2	1	8	63	\N	\N	-3.2041800	29.7072300	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
166	3	BI-206	BI-206-Musema-Gihororo-FOSA1	1	8	63	\N	\N	-3.0803200	29.8169600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
167	3	BI-207	BI-207-Musema-Gikomero-FOSA2	1	8	63	\N	\N	-3.1459800	29.8252800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
168	3	BI-208	BI-208-Musema-Nyabitwe-FOSA1	1	8	63	\N	\N	-3.2094600	29.7420600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
169	3	BI-210	BI-210-Buye-Gatobo-FOSA1	1	13	94	\N	\N	-2.8629700	29.9558000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
170	3	BI-211	BI-211-Buye-Sabunda-FOSA2	1	13	94	\N	\N	-2.9507000	29.9102400	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
171	3	BI-212	BI-212-Buye-Buziragahama-FOSA2	1	13	95	\N	\N	-2.8061700	29.7789100	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
172	3	BI-213	BI-213-Buye-Kagozi-FOSA2	1	13	95	\N	\N	-2.8414300	29.7651600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
173	3	BI-215	BI-215-Buye-Kagoma-FOSA3	1	13	96	\N	\N	-2.8501600	29.8310700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
174	3	BI-216	BI-216-Buye-Kinyovu-FOSA2	1	13	96	\N	\N	-2.8222800	29.9174600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
175	3	BI-217	BI-217-Buye-Hc Nyamurenza-FOSA3	1	13	96	\N	\N	-2.7993900	29.8899000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
176	3	BI-218	BI-218-Kiremba-Kibuye-FOSA1	1	13	97	\N	\N	-2.7762300	30.0789600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
177	3	BI-219	BI-219-Kiremba-Nyamarobe-FOSA1	1	13	97	\N	\N	-2.7866700	30.0486200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
178	3	BI-220	BI-220-Kiremba-Hc  Gakere-FOSA3	1	13	97	\N	\N	-2.8431400	30.0576800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
179	3	BI-221	BI-221-Kiremba-Bisiga-FOSA2	1	13	98	\N	\N	-2.6965810	29.9792789	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
180	3	BI-222	BI-222-Kiremba-Higiro-FOSA1	1	13	98	\N	\N	-2.7887100	29.9197800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
181	3	BI-223	BI-223-Kiremba-Masama-FOSA2	1	13	98	\N	\N	-2.6870200	29.9567400	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
182	3	BI-224	BI-224-Kiremba-Ndihwe-FOSA3	1	13	98	\N	\N	-2.7527800	30.0376600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
183	3	BI-225	BI-225-Kiremba-Nyamugari-FOSA2	1	13	98	\N	\N	-2.7550847	29.9347100	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
184	3	BI-226	BI-226-Kiremba-Gasezerwa-FOSA3	1	13	99	\N	\N	-2.8942987	30.1116936	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
185	3	BI-227	BI-227-Kiremba-Gisha-FOSA2	1	13	99	\N	\N	-2.9345500	29.9510400	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
186	3	BI-228	BI-228-Kiremba-Kananira-FOSA3	1	13	99	\N	\N	-2.9411600	30.1284800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
187	3	BI-229	BI-229-Kiremba-Kigomero-FOSA2	1	13	99	\N	\N	-3.0412000	29.3130700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
188	3	BI-230	BI-230-Kiremba-Nyagatovu-FOSA2	1	13	99	\N	\N	-2.8753900	30.1622700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
189	3	BI-231	BI-231-Ngozi-Bigera-FOSA2	1	13	100	\N	\N	-2.8670800	29.6837400	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
190	3	BI-232	BI-232-Ngozi-Kinyami-FOSA1	1	13	100	\N	\N	-2.8253100	29.6813200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
191	3	BI-233	BI-233-Ngozi-Nyange-FOSA1	1	13	100	\N	\N	-2.8992400	29.6921000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
192	3	BI-234	BI-234-Ngozi-Gakeceri-FOSA3	1	13	101	\N	\N	-2.8992500	29.7735300	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
193	3	BI-235	BI-235-Ngozi-Makaba-FOSA1	1	13	101	\N	\N	-2.9926100	29.8312500	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
195	3	BI-237	BI-237-Ngozi-Mwungere-FOSA2	1	13	101	\N	\N	-2.9397800	29.7886100	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
196	3	BI-238	BI-238-Ngozi-Shango -FOSA2	1	13	101	\N	\N	-2.9459900	29.8345200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
197	3	BI-239	BI-239-Ngozi-Mubanga2-FOSA2	1	13	102	\N	\N	-2.9817900	29.9625500	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
198	3	BI-241	BI-241-Ngozi-Ruyaga-FOSA1	1	13	102	\N	\N	-3.0111100	29.9106200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
199	3	BI-242	BI-242-Ngozi-Taba1-FOSA1	1	13	102	\N	\N	-2.9532800	29.9798100	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
200	3	BI-243	BI-243-Ngozi-Hc Mubanga1-FOSA2	1	13	102	\N	\N	-3.0099700	29.9634300	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
201	3	BI-244	BI-244-Bururi-Bamba-FOSA2	1	3	\N	\N	\N	-3.9401500	29.7616300	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
202	3	BI-245	BI-245-Bururi-Gahago-FOSA2	1	3	17	\N	\N	-4.0641163	29.6824558	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
203	3	BI-247	BI-247-Bururi-Kajabure-FOSA2	1	3	17	\N	\N	-4.1038300	29.6065700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
204	3	BI-248	BI-248-Bururi-Mubuga-FOSA4	1	3	17	\N	\N	-3.8855263	29.5870543	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
205	3	BI-249	BI-249-Bururi-Ndagano-FOSA2	1	3	17	\N	\N	-4.0121701	29.6725878	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
206	3	BI-250	BI-250-Bururi-Nyagatovu-FOSA2	1	3	17	\N	\N	-3.9580909	29.7467589	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
207	3	BI-251	BI-251-Bururi-Nyantobo-FOSA2	1	3	17	\N	\N	-3.9964600	29.6076500	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
208	3	BI-252	BI-252-Bururi-Nyavyamo-FOSA2	1	3	17	\N	\N	-3.9105100	29.6973500	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
209	3	BI-253	BI-253-Bururi-Bugeni-FOSA1	1	3	18	\N	\N	-4.0680900	29.6428500	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
210	3	BI-255	BI-255-Bururi-Gitsiro-FOSA2	1	3	18	\N	\N	-4.0152600	29.5704900	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
211	3	BI-257	BI-257-Bururi-Rweza-FOSA3	1	3	18	\N	\N	-4.1038600	29.6063900	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
212	3	BI-258	BI-258-Matana-Bihanga -FOSA2	1	3	19	\N	\N	-3.7678714	29.6833844	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
213	3	BI-260	BI-260-Matana-Nyagihotora-FOSA3	1	3	19	\N	\N	-3.7222300	29.7379400	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
214	3	BI-262	BI-262-Matana-Kibezi-FOSA2	1	3	20	\N	\N	-3.6997479	29.5170186	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
215	3	BI-263	BI-263-Rutovu-Bigomogomo-FOSA2	1	3	21	\N	\N	-3.8523800	29.9185800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
216	3	BI-264	BI-264-Rutovu-Condi-FOSA1	1	3	21	\N	\N	-3.7953104	29.8457346	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
217	3	BI-265	BI-265-Rutovu-Kivubo-FOSA1	1	3	21	\N	\N	-3.8143100	29.8796900	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
218	3	BI-266	BI-266-Rutovu-Muhweza-FOSA3	1	3	21	\N	\N	-3.9829900	29.8348000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
219	3	BI-267	BI-267-Rutovu-Ruhando-FOSA2	1	3	21	\N	\N	-3.8951800	29.9738700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
220	3	BI-268	BI-268-Rutovu-Horezo-FOSA2	1	3	22	\N	\N	-3.8500700	29.5781100	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
221	3	BI-269	BI-269-Rutovu-Kiruri-FOSA2	1	3	22	\N	\N	-3.7091300	29.4935400	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
222	3	BI-270	BI-270-Rutovu-Muheka -FOSA1	1	3	22	\N	\N	-3.8733300	29.5898100	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
223	3	BI-271	BI-271-Rutovu-Ndago-FOSA2	1	3	22	\N	\N	-3.8160200	29.5446600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
224	3	BI-272	BI-272-Gitega-Bukinga -FOSA1	1	6	35	\N	\N	-3.2976700	29.8747800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
225	3	BI-273	BI-273-Gitega-Gasunu-FOSA4	1	6	35	\N	\N	-3.3592000	29.9729400	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
226	3	BI-274	BI-274-Gitega-Muremera -FOSA2	1	6	35	\N	\N	-3.3438600	29.9105300	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
227	3	BI-275	BI-275-Gitega-Mukanda-FOSA1	1	6	36	\N	\N	-3.2956700	30.1536900	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
228	3	BI-277	BI-277-Gitega-Ceru-FOSA3	1	6	36	\N	\N	-3.4413400	29.9583300	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
229	3	BI-279	BI-279-Kibuye-Bukwavu-FOSA2	1	6	38	\N	\N	-3.7013326	29.9650428	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
230	3	BI-280	BI-280-Kibuye-Bunyuka-FOSA2	1	6	38	\N	\N	-3.7351600	29.9424000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
231	3	BI-281	BI-281-Kibuye-Rukoki-FOSA2	1	6	38	\N	\N	-3.7305200	29.9936400	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
232	3	BI-282	BI-282-Kibuye-Buraza-FOSA4	1	6	39	\N	\N	-3.7462200	29.9027600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
233	3	BI-283	BI-283-Kibuye-Buriza-FOSA2	1	6	39	\N	\N	-3.7843500	29.8817000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
234	3	BI-285	BI-285-Kibuye-Nyarunazi-FOSA2	1	6	39	\N	\N	-3.7853300	29.9589000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
235	3	BI-286	BI-286-Kibuye-Buhoro-FOSA1	1	6	40	\N	\N	-3.5179100	30.0495800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
236	3	BI-287	BI-287-Kibuye-Gisikara-FOSA2	1	6	40	\N	\N	-3.6666100	30.0456600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
237	3	BI-288	BI-288-Kibuye-Ruhanza -FOSA2	1	6	40	\N	\N	-3.6095591	30.0203199	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
238	3	BI-289	BI-289-Kibuye-Karoba-FOSA3	1	6	41	\N	\N	-3.5130400	29.9284700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
239	3	BI-290	BI-290-Kibuye-Murenda-FOSA2	1	6	41	\N	\N	-3.6017100	29.9498000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
240	3	BI-292	BI-292-Mutaho-Busangana-FOSA2	1	6	42	\N	\N	-3.2582500	29.8296500	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
241	3	BI-293	BI-293-Mutaho-Nyakeru-FOSA4	1	6	42	\N	\N	-3.2377600	29.9236300	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
242	3	BI-295	BI-295-Mutaho-Nyamagana-FOSA2	1	6	43	\N	\N	-3.1813852	29.8719781	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
243	3	BI-296	BI-296-Mutaho-Nzove-FOSA2	1	6	43	\N	\N	-3.0997800	29.8448000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
244	3	BI-298	BI-298-Ryasoro-Mugaruro-FOSA3	1	6	44	\N	\N	-3.5909400	29.9078600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
245	3	BI-299	BI-299-Ryasoro-Nyabitanga-FOSA2	1	6	44	\N	\N	-3.6577500	29.9028700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
246	3	BI-300	BI-300-Ryasoro-Rurimbi-FOSA2	1	6	44	\N	\N	-3.6449500	29.9070000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
247	3	BI-301	BI-301-Ryasoro-Biziya-FOSA2	1	6	45	\N	\N	-3.5561800	29.7865100	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
248	3	BI-302	BI-302-Ryasoro-Bukoro-FOSA2	1	6	45	\N	\N	-3.5455800	29.8689800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
249	3	BI-303	BI-303-Ryasoro-Murambi-FOSA1	1	6	45	\N	\N	-3.6189594	29.8295043	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
250	3	BI-304	BI-304-Ryasoro-Mpunge -FOSA3	1	6	46	\N	\N	-3.6480200	29.7767300	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
251	3	BI-305	BI-305-Ryasoro-Nyakarambo-FOSA2	1	6	46	\N	\N	-3.6858845	29.8437147	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
252	3	BI-308	BI-308-Ryasoro-Ryansoro-FOSA2	1	6	46	\N	\N	-3.7125100	29.7923000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
253	3	BI-309	BI-309-Fota-Gitara-FOSA1	1	12	88	\N	\N	-3.5563900	29.6365900	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
254	3	BI-310	BI-310-Fota-Kibimba-FOSA2	1	12	88	\N	\N	-3.5832100	29.6284800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
255	3	BI-311	BI-311-Fota-Buziracanda-FOSA2	1	12	89	\N	\N	-3.3609000	29.7362000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
256	3	BI-312	BI-312-Fota-Ndava-FOSA3	1	12	89	\N	\N	-3.3777777	29.7798840	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
257	3	BI-313	BI-313-Fota-Nyabisaka-FOSA2	1	12	89	\N	\N	-3.3314800	29.8223300	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
258	3	BI-314	BI-314-Fota-Murambi-FOSA2	1	12	90	\N	\N	-3.3801900	29.6077200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
259	3	BI-316	BI-316-Fota-Rwintare-FOSA3	1	12	90	\N	\N	-3.5176900	29.6592600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
260	3	BI-317	BI-317-Fota-Yanza-FOSA1	1	12	90	\N	\N	-3.3900100	29.6045558	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
261	3	BI-318	BI-318-Kibumbu-Buburu-FOSA1	1	12	91	\N	\N	-3.7526600	29.6976300	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
262	3	BI-319	BI-319-Kibumbu-Rorero-FOSA1	1	12	91	\N	\N	-3.5681700	29.7402500	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
263	3	BI-320	BI-320-Kibumbu-Gatwe-FOSA1	1	12	92	\N	\N	-3.5620000	29.7314000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
264	3	BI-321	BI-321-Kibumbu-Kinyonzo-FOSA2	1	12	92	\N	\N	-3.4702000	29.8085200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
265	3	BI-322	BI-322-Kibumbu-Rutyazo-FOSA1	1	12	92	\N	\N	-3.4401000	29.7033700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
266	3	BI-323	BI-323-Kibumbu-Centre Médical-FOSA2	1	12	93	\N	\N	-3.4113300	29.8548200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
267	3	BI-324	BI-324-Kibumbu-Kibungere-FOSA1	1	12	93	\N	\N	-3.5409100	30.0464800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
268	3	BI-325	BI-325-Kibumbu-Kirambi-FOSA3	1	12	93	\N	\N	-3.4222600	29.9185900	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
269	3	BI-326	BI-326-Kibumbu-Munago-FOSA2	1	12	93	\N	\N	-3.5220100	29.8444500	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
270	3	BI-327	BI-327-Kibumbu-Nyakaraye-FOSA2	1	12	93	\N	\N	-3.4313838	29.7887421	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
271	3	BI-329	BI-329-Gahombo-Kanyankuru-FOSA2	1	8	58	\N	\N	-2.9802121	29.5560419	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
272	3	BI-330	BI-330-Kayanza-Mugoyi-FOSA1	1	8	59	\N	\N	-2.8637244	29.5773921	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
273	3	BI-331	BI-331-Kayanza-Musonge-FOSA1	1	8	59	\N	\N	-3.0401475	29.6391464	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
274	3	BI-334	BI-334-Matana-Ruzira-FOSA2	1	3	19	\N	\N	-2.7010250	29.1014453	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
275	3	BI-335	BI-335-Gitega-Pss Kiriba-FOSA1	1	6	35	\N	\N	-3.3503983	29.9574734	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
276	3	BI-336	BI-336-Gitega-Pss Mutobo-FOSA1	1	6	34	\N	\N	-3.3735452	29.9063804	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
277	3	BI-337	BI-337-Musema-Munyinya-FOSA1	1	8	37	\N	\N	-3.1414528	29.6628257	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
278	3	BI-338	BI-338-Gitega-Rubamvyi-FOSA1	1	6	37	\N	\N	-3.4880378	29.9974089	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
279	3	BI-348	BI-348-Butezi-Biyogwa-FOSA2	1	16	115	\N	\N	-3.3861111	30.1930556	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
280	3	BI-349	BI-349-Butezi-Burenza-FOSA4	1	16	76	\N	\N	-3.4845700	30.1060600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
281	3	BI-350	BI-350-Butezi-Gakonko-FOSA1	1	16	115	\N	\N	-3.6428100	30.1331300	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
282	3	BI-351	BI-351-Butezi-Mugege-FOSA2	1	16	115	\N	\N	-3.5847500	30.1939600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
283	3	BI-352	BI-352-Butezi-Rugongo-FOSA2	1	16	115	\N	\N	-3.4556600	30.1632700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
284	3	BI-353	BI-353-Butezi-Kwisumo-FOSA3	1	16	77	\N	\N	-3.3620900	30.2690700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
285	3	BI-354	BI-354-Gisuru-Kabuyenge-FOSA3	1	16	118	\N	\N	-3.4557000	30.4999300	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
286	3	BI-355	BI-355-Gisuru-Kingoro-FOSA2	1	16	118	\N	\N	-3.4750000	30.5738889	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
287	3	BI-356	BI-356-Gisuru-Nyabigozi-FOSA2	1	16	77	\N	\N	-3.4021900	30.4572100	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
288	3	BI-357	BI-357-Gisuru-Nyabitare-FOSA3	1	16	77	\N	\N	-3.4781300	30.3819200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
289	3	BI-358	BI-358-Gisuru-Ruyaga-FOSA2	1	16	118	\N	\N	-3.3694300	30.5115200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
290	3	BI-359	BI-359-Gisuru-Yogero-FOSA2	1	16	118	\N	\N	-3.5166000	30.4607700	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
291	3	BI-360	BI-360-Kinyinya-Kabanga-FOSA3	1	16	\N	\N	\N	-3.6288200	30.4070800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
292	3	BI-361	BI-361-Kinyinya-Mayanza-FOSA2	1	16	120	\N	\N	-3.6612200	30.3394000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
293	3	BI-362	BI-362-Kinyinya-Musumba-FOSA3	1	16	120	\N	\N	-3.5590600	30.3457100	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
294	3	BI-363	BI-363-Kinyinya-Nyaruganda-FOSA2	1	16	121	\N	\N	-3.6521200	30.1911600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
295	3	BI-364	BI-364-Ruyigi-Kirambi-FOSA 2	1	16	122	\N	\N	-3.3198300	30.4705400	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
296	3	BI-365	BI-365-Ruyigi-Mubavu-FOSA2	1	16	122	\N	\N	-3.3298800	30.3992400	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
297	3	BI-367	BI-367-Ruyigi-Buruhukiro-FOSA2	1	16	123	\N	\N	-3.4021900	30.4572100	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
298	3	BI-368	BI-368-RUYIGI-Dutwe-FOSA 3	1	16	123	\N	\N	-3.4437000	30.3140000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
299	3	BI-369	BI-369-Ruyigi-Kigamba-FOSA 2	1	16	123	\N	\N	-3.4166100	30.2366000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
300	3	BI-370	BI-370-Ruyigi-NYAGUTOHA-FOSA 2	1	16	123	\N	\N	-3.4318200	30.3526800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
301	3	BI-371	BI-371-Gisuru-Kabingo-FOSA3	1	16	118	\N	\N	-3.3880556	30.5497222	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
302	3	BI-372	BI-372-Kinyinya-Karindo-FOSA2	1	16	120	\N	\N	-3.6050000	30.3511111	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
303	3	BI-373	BI-373-Cankuzo-Gatungurwe -FOSA3	1	4	23	\N	\N	-3.1750000	30.6055556	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
304	3	BI-374	BI-374-Cankuzo-Minyare -FOSA3	1	4	23	\N	\N	-3.2176400	30.4927600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
305	3	BI-375	BI-375-Cankuzo-Musenyi -FOSA1	1	4	23	\N	\N	-3.2149600	30.6129000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
306	3	BI-376	BI-376-Cankuzo-Cendajuru-FOSA2	1	4	24	\N	\N	-3.3032200	30.5875100	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
307	3	BI-377	BI-377-Cankuzo-Gashigwe -FOSA3	1	4	24	\N	\N	-3.3675800	30.5819200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
308	3	BI-378	BI-378-Cankuzo-Misugi -FOSA3	1	4	24	\N	\N	-3.2795100	30.7567200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
309	3	BI-379	BI-379-Cankuzo-Nyamugari-FOSA2	1	4	24	\N	\N	-3.3319444	30.5552778	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
310	3	BI-380	BI-380-Cankuzo-Gitanga -FOSA3	1	4	25	\N	\N	-2.9977778	30.6188889	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
311	3	BI-381	BI-381-Cankuzo-Humure -FOSA2	1	4	25	\N	\N	-3.1109200	30.5860600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
312	3	BI-382	BI-382-Cankuzo-Nyarurambi -FOSA2	1	4	25	\N	\N	-3.1519444	30.4541667	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
313	3	BI-383	BI-383-Cankuzo-Rujungu-FOSA1	1	4	25	\N	\N	-2.9286111	30.5788889	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
314	3	BI-384	BI-384-Cankuzo-Shinge -FOSA2	1	4	25	\N	\N	-2.9707500	30.5675300	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
315	3	BI-386	BI-386-Murore-Gitwenge -FOSA3	1	4	\N	\N	\N	-3.1959500	30.7070800	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
316	3	BI-388	BI-388-Murore-Murago -FOSA2	1	4	26	\N	\N	-3.2566667	30.6936111	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
317	3	BI-389	BI-389-Murore-Rusigabangazi -FOSA3	1	4	26	\N	\N	-3.2450000	30.7791667	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
318	3	BI-390	BI-390-Murore-Gishungo-FOSA3	1	4	27	\N	\N	-3.0691300	30.6793200	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
319	3	BI-392	BI-392-Murore-Rusagamba -FOSA2	1	4	27	\N	\N	-3.0606300	30.6751600	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
320	3	BI-003	BI-003-Buhinyuza- Mabago-ES1	1	11	75	\N	\N	-3.0216470	30.3347160	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
321	3	BI-005	BI-005-Buhinyuza- Ntobwe-ES1	1	11	75	\N	\N	-2.9362140	30.3910890	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
322	3	BI-026	BI-026-Gashoho-Burambira-ES1	1	11	59	\N	\N	-2.7280000	30.1540000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
323	3	BI-027	BI-027-Gashoho-Buvumbi-ES1	1	11	59	\N	\N	-2.7050000	30.2480000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
324	3	BI-029	BI-029-Gashoho-Gisanze Ii-ES1	1	11	59	\N	\N	-2.7791700	30.1817520	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
325	3	BI-030	BI-030-Gashoho-Gisanze Iii-ES1	1	11	59	\N	\N	-2.7791700	30.1817520	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
326	3	BI-031	BI-031-Gashoho-Gisebeyi-ES1	1	11	59	\N	\N	-2.8110000	30.1740000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
327	3	BI-032	BI-032-Gashoho-Kinyami-ES1	1	11	34	\N	\N	-2.7950000	30.1490000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
328	3	BI-033	BI-033-Gashoho-Kobero-ES1	1	11	34	\N	\N	-2.7710000	30.1580000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
329	3	BI-036	BI-036-Gashoho-Muruta-ES1	1	11	76	\N	\N	-2.8170000	30.1160000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
330	3	BI-037	BI-037-Gashoho-Musama-ES1	1	11	76	\N	\N	-2.7170000	30.2100000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
331	3	BI-039	BI-039-Gasorwe- Buringa-EC1	1	11	76	\N	\N	-2.8907040	30.2000010	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
332	3	BI-041	BI-041-Gasorwe- Rusimbuko-ES1	1	11	77	\N	\N	-2.8907060	30.1999350	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
333	3	BI-042	BI-042-Gasorwe-Bihogo I-ES1	1	11	77	\N	\N	-2.8850000	30.2080000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
334	3	BI-056	BI-056-Giteranyi-Mugano-ES1	1	11	77	\N	\N	-2.5890000	30.4320000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
335	3	BI-059	BI-059-Giteranyi-Rubenga-ES1	1	11	37	\N	\N	-2.5580000	30.4330000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
336	3	BI-064	BI-064-Muyinga- Butihinda-ES1	1	11	\N	\N	\N	-2.6470000	30.2000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
337	3	BI-065	BI-065-Muyinga- Mizuga-EC1	1	11	\N	\N	\N	-2.9280000	30.2700000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
338	3	BI-068	BI-068-Muyinga-Bwica-ES1	1	11	\N	\N	\N	-2.8966890	30.2850620	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
339	3	BI-070	BI-070-Muyinga-Musenyi-ES1	1	11	\N	\N	\N	-2.7544696	29.0771842	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
340	3	BI-071	BI-071-Muyinga-Nyamirambo-EC1	1	11	\N	\N	\N	-2.9387620	29.4256980	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
341	3	BI-075	BI-075-Mwakiro- Mukungu-ES1	1	11	\N	\N	\N	-3.0429030	30.3115060	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
342	3	BI-076	BI-076-Mwakiro- Rusheri 1-ES1	1	11	\N	\N	\N	-3.0990000	30.2520000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
343	3	BI-077	BI-077-Mwakiro-Bonero-Mwakiro-ES1	1	11	\N	\N	\N	-3.0320000	30.3120000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
344	3	BI-078	BI-078-Mwakiro-Gahemba I-EC1	1	11	\N	\N	\N	-3.0870000	30.2740000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
345	3	BI-081	BI-081-Mwakiro-Karehe-ES1	1	11	\N	\N	\N	-3.1982330	29.9765500	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
346	3	BI-083	BI-083-Mwakiro-Mwakiro I-ES1	1	11	\N	\N	\N	-3.1320000	30.2930000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
347	3	BI-085	BI-085-Mwakiro-Rusheri Ii-ES1	1	11	\N	\N	\N	-3.1083460	30.2383290	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
348	3	BI-100	BI-100-Gashikanwa-Gatabo-ES1	1	13	\N	\N	\N	-2.9270000	29.9380000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
349	3	BI-101	BI-101-Gashikanwa-Gatobo-ES1	1	13	\N	\N	\N	-2.8790000	29.7350000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
350	3	BI-105	BI-105-Gashikanwa-Rutambwe 2-ES1	1	13	\N	\N	\N	-2.9250000	29.9310000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
351	3	BI-125	BI-125-Ruhororo-Cagura-ES1	1	13	\N	\N	\N	-3.0410000	29.9070000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
352	3	BI-126	BI-126-Ruhororo-Gitamo-ES1	1	13	\N	\N	\N	-3.0830000	29.9140000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
353	3	BI-129	BI-129-Buhinyuza- Kara-ES1	1	11	75	\N	\N	-2.9863850	30.2926620	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
354	3	BI-153	BI-153-Bugendana-Kivuvu Ii-EC1	1	6	\N	\N	\N	-3.2577000	29.9876000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
355	3	BI-175	BI-175-Nyarusange-Bukoroii-EC1	1	6	\N	\N	\N	-3.5409900	29.8671670	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
356	3	BI-177	BI-177-Nyarusange-Gatwaro-ES1	1	6	\N	\N	\N	-3.6184680	29.8110210	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
357	3	BI-182	BI-182-Ryansoro-Mahonda-ES1	1	6	\N	\N	\N	-3.6691500	29.8494440	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
358	3	BI-257	BI-257-Ntega-Kanabugiri-ES1	1	9	\N	\N	\N	-2.6206190	30.0276000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
359	3	BI-301	BI-301-Bubanza-Cimbizi-EC1	1	1	\N	\N	\N	-3.0813000	29.3176000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
361	3	BI-325	BI-325-Musigati-Rugeyo-EC1	1	1	\N	\N	\N	2.9501534	29.4569457	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
362	3	BI-361	BI-361-Rugazi-Kirengane-ES1	1	1	\N	\N	\N	3.2146218	29.4461692	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
363	3	BI-362	BI-362-Rugazi-Mabuye-EC1	1	1	\N	\N	\N	3.2134683	29.4196283	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
364	3	BI-363	BI-363-Rugazi-Manege-ES1	1	1	\N	\N	\N	3.2459467	29.4246667	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
365	3	BI-365	BI-365-Rugazi-Nyagatobe I -EC1	1	1	\N	\N	\N	3.2425228	29.4363627	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
366	3	BI-366	BI-366-Rugazi-Nyunzwe-ES1	1	1	\N	\N	\N	3.1149160	29.1402723	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
367	3	BI-385	BI-385-Bukinanyana- Bugarama-ES1	1	5	\N	\N	\N	-2.9363890	29.4563890	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
368	3	BI-395	BI-395-Bukinanyana-Jabwe-ES1	1	5	\N	\N	\N	-2.8422220	29.2786110	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
369	3	BI-409	BI-409-Bukinanyana-Runege-ES1	1	5	\N	\N	\N	-3.1297380	29.4319790	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
370	3	BI-448	BI-448-Buganda-Mbubi -ES1	1	5	\N	\N	\N	2.9533666	29.2195930	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
371	3	BI-449	BI-449-Buganda-Murambi -ES1	1	5	\N	\N	\N	2.9174290	29.1511181	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
372	3	BI-451	BI-451-Buganda-Ruhagarika -ES1	1	5	\N	\N	\N	2.9224650	29.1734133	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
373	3	AMD-748	Site AMD 748	1	1	1	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
374	3	AMD-749	Site AMD 749	1	1	4	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
375	3	AMD-750	Site AMD 750	1	2	10	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
376	3	AMD-751	Site AMD 751	1	2	13	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
377	3	AMD-752	Site AMD 752	1	2	15	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
378	3	AMD-753	Site AMD 753	1	3	17	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
379	3	AMD-754	Site AMD 754	1	3	19	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
380	3	AMD-755	Site AMD 755	1	4	23	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
381	3	AMD-756	Site AMD 756	1	4	26	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
382	3	AMD-757	Site AMD 757	1	5	28	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
383	3	AMD-758	Site AMD 758	1	5	125	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
384	3	AMD-759	Site AMD 759	1	5	30	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
385	3	AMD-760	Site AMD 760	1	6	36	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
386	3	AMD-761	Site AMD 761	1	6	38	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
387	3	AMD-762	Site AMD 762	1	6	43	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
388	3	AMD-763	Site AMD 763	1	7	51	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
389	3	AMD-764	Site AMD 764	1	7	55	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
390	3	AMD-765	Site AMD 765	1	8	57	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
391	3	AMD-766	Site AMD 766	1	8	126	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
392	3	AMD-767	Site AMD 767	1	8	115	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
393	3	AMD-768	Site AMD 768	1	10	67	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
394	3	AMD-769	Site AMD 769	1	10	69	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
395	3	AMD-770	Site AMD 770	1	11	59	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
396	3	AMD-771	Site AMD 771	1	11	37	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
397	3	AMD-772	Site AMD 772	1	11	76	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
398	3	AMD-773	Site AMD 773	1	12	89	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
399	3	AMD-774	Site AMD 774	1	12	127	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
400	3	AMD-775	Site AMD 775	1	13	101	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
401	3	AMD-776	Site AMD 776	1	13	97	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
402	3	AMD-777	Site AMD 777	1	13	101	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
403	3	AMD-778	Site AMD 778	1	14	105	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
404	3	AMD-779	Site AMD 779	1	14	109	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
405	3	AMD-780	Site AMD 780	1	15	111	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
406	3	AMD-781	Site AMD 781	1	15	114	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
407	3	AMD-782	Site AMD 782	1	16	118	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
408	3	AMD-783	Site AMD 783	1	16	129	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
409	3	AMD-784	Site AMD 784	1	16	115	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
410	3	AMD-785	Site AMD 785	1	16	123	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
411	3	UCP-786	Site UCP	1	2	128	\N	\N	-1.0000000	-1.0000000	\N	\N	\N	0	1	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	\N	\N	\N	\N	\N	\N	\N	\N
137	3	BI-169	BI-169-Mpanda-Amahoro De Kag-FOSA2	1	1	3	\N	\N	-3.1570900	29.2804600	\N	\N	\N	0	4	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	714	\N	\N	\N	\N	\N	\N	\N
194	3	BI-236	BI-236-Ngozi-Mugomera-FOSA2	1	13	101	\N	\N	-2.9806200	29.9886800	\N	\N	\N	0	4	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	711	\N	\N	\N	\N	\N	\N	\N
360	3	BI-316	BI-316-Gihanga-Kagwema II- EC1	1	\N	76	\N	\N	-3.1447222	29.2763889	\N	\N	\N	0	4	2026-10-19 22:59:41.343157+00	2026-10-19 22:59:41.343157+00	710	\N	\N	\N	\N	\N	\N	\N
\.


--
-- TOC entry 5162 (class 0 OID 69461)
-- Dependencies: 780
-- Data for Name: source_energie; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.source_energie (id, description) FROM stdin;
1	Réseau électrique
2	Solaire
3	Groupe électrogène
4	Hybride
\.


--
-- TOC entry 5164 (class 0 OID 69467)
-- Dependencies: 782
-- Data for Name: statut_commande; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.statut_commande (statut_commande_id, description) FROM stdin;
1	Soumise
2	Partiellement reçue
3	Reçue
4	Annulée
5	Suspendu
\.


--
-- TOC entry 5166 (class 0 OID 69471)
-- Dependencies: 784
-- Data for Name: statut_equipement; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.statut_equipement (id, libelle) FROM stdin;
1	En stock
2	Sorti
3	Installé
4	Opérationnel
5	Remplacé
6	En panne
7	Périmé
\.


--
-- TOC entry 5168 (class 0 OID 69475)
-- Dependencies: 786
-- Data for Name: statut_projet; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.statut_projet (id, description) FROM stdin;
1	Brouillon
2	Actif
3	En attente
4	Terminé
5	Annulé
6	SUSPENDU
\.


--
-- TOC entry 5170 (class 0 OID 69481)
-- Dependencies: 788
-- Data for Name: stock; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.stock (stock_id, type_equipement_id, quantite, created_at) FROM stdin;
6	2	40	2026-07-21 16:02:24.812204
8	9	200	2026-07-31 10:37:25.383208
10	3	20	2026-08-27 15:31:08.830198
9	5	10	2026-08-27 15:27:12.286693
1	1	376	2026-07-09 16:59:54.220135
7	4	58	2026-07-22 10:08:00.996151
\.


--
-- TOC entry 5172 (class 0 OID 69487)
-- Dependencies: 790
-- Data for Name: synchronisation_odk; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.synchronisation_odk (synchronisation_id, fiche_id, instance_id_odk, submission_id, formulaire_id, version_formulaire, donnees_brutes, recu_at, traite_at, erreur_traitement) FROM stdin;
\.


--
-- TOC entry 5174 (class 0 OID 69495)
-- Dependencies: 792
-- Data for Name: type_bailleur; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.type_bailleur (id, code, name) FROM stdin;
1	Bank	Banque commerciale
2	GOV	Gouvernement
3	PTF	Partenaire technique et financier
4	ONU	Agence des Nations Unies
5	ONG	Organisation non gouvernementale
6	FDN	Fondation
7	IFI	Institution financière internationale
8	PRV	Entreprise privée
9	ASS	Association
10	REL	Organisation religieuse
\.


--
-- TOC entry 5176 (class 0 OID 69499)
-- Dependencies: 794
-- Data for Name: type_equipement; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.type_equipement (id, code, description) FROM stdin;
1	KIT	Kit Starlink
2	RTR	Routeur QoS
3	SWT	Switch / Commutateur
4	CBL	Câble
5	MAT	Support / Mât
6	OND	Onduleur
7	BAT	Batterie
8	REC	Pièce de rechange
9	2	TEST
\.


--
-- TOC entry 5178 (class 0 OID 69503)
-- Dependencies: 796
-- Data for Name: type_mouvement; Type: TABLE DATA; Schema: nyakiriza; Owner: postapp
--

COPY nyakiriza.type_mouvement (id, libelle, description, code) FROM stdin;
1	Entrée	\N	ENTREE
2	Sortie	\N	SORTIE
\.


--
-- TOC entry 5221 (class 0 OID 0)
-- Dependencies: 816
-- Name: affectations_agents_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.affectations_agents_id_seq', 1, false);


--
-- TOC entry 5222 (class 0 OID 0)
-- Dependencies: 812
-- Name: agents_competences_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.agents_competences_id_seq', 1, false);


--
-- TOC entry 5223 (class 0 OID 0)
-- Dependencies: 808
-- Name: agents_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.agents_id_seq', 1, false);


--
-- TOC entry 5224 (class 0 OID 0)
-- Dependencies: 714
-- Name: bailleur_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.bailleur_id_seq', 3, true);


--
-- TOC entry 5225 (class 0 OID 0)
-- Dependencies: 716
-- Name: commande_commande_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.commande_commande_id_seq', 16, true);


--
-- TOC entry 5226 (class 0 OID 0)
-- Dependencies: 718
-- Name: commune_commune_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.commune_commune_id_seq', 123, true);


--
-- TOC entry 5227 (class 0 OID 0)
-- Dependencies: 810
-- Name: competences_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.competences_id_seq', 4, true);


--
-- TOC entry 5228 (class 0 OID 0)
-- Dependencies: 720
-- Name: controle_catalogue_controle_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.controle_catalogue_controle_id_seq', 32, true);


--
-- TOC entry 5229 (class 0 OID 0)
-- Dependencies: 722
-- Name: controle_reponse_reponse_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.controle_reponse_reponse_id_seq', 992, true);


--
-- TOC entry 5230 (class 0 OID 0)
-- Dependencies: 724
-- Name: devises_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.devises_id_seq', 2, true);


--
-- TOC entry 5231 (class 0 OID 0)
-- Dependencies: 726
-- Name: district_district_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.district_district_id_seq', 57, true);


--
-- TOC entry 5232 (class 0 OID 0)
-- Dependencies: 822
-- Name: district_sanitaire_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.district_sanitaire_id_seq', 90, true);


--
-- TOC entry 5233 (class 0 OID 0)
-- Dependencies: 818
-- Name: enrolements_agents_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.enrolements_agents_id_seq', 1, false);


--
-- TOC entry 5234 (class 0 OID 0)
-- Dependencies: 728
-- Name: entrepots_entrepot_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.entrepots_entrepot_id_seq', 3, true);


--
-- TOC entry 5235 (class 0 OID 0)
-- Dependencies: 730
-- Name: equipements_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.equipements_id_seq', 1248, true);


--
-- TOC entry 5236 (class 0 OID 0)
-- Dependencies: 814
-- Name: equipes_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.equipes_id_seq', 1, false);


--
-- TOC entry 5237 (class 0 OID 0)
-- Dependencies: 732
-- Name: fiche_acceptation_fiche_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.fiche_acceptation_fiche_id_seq', 31, true);


--
-- TOC entry 5238 (class 0 OID 0)
-- Dependencies: 734
-- Name: fiche_installateur_fiche_installateur_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.fiche_installateur_fiche_installateur_id_seq', 9, true);


--
-- TOC entry 5239 (class 0 OID 0)
-- Dependencies: 806
-- Name: fonctions_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.fonctions_id_seq', 2, true);


--
-- TOC entry 5240 (class 0 OID 0)
-- Dependencies: 736
-- Name: fournisseur_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.fournisseur_id_seq', 5, true);


--
-- TOC entry 5241 (class 0 OID 0)
-- Dependencies: 738
-- Name: installateur_installateur_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.installateur_installateur_id_seq', 6, true);


--
-- TOC entry 5242 (class 0 OID 0)
-- Dependencies: 740
-- Name: installation_installation_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.installation_installation_id_seq', 38, true);


--
-- TOC entry 5243 (class 0 OID 0)
-- Dependencies: 742
-- Name: installation_kit_starlink_json_id_json_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.installation_kit_starlink_json_id_json_seq', 3, true);


--
-- TOC entry 5244 (class 0 OID 0)
-- Dependencies: 744
-- Name: journal_audit_audit_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.journal_audit_audit_id_seq', 9, true);


--
-- TOC entry 5245 (class 0 OID 0)
-- Dependencies: 746
-- Name: logistique_chauffeur_chauffeur_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.logistique_chauffeur_chauffeur_id_seq', 6, true);


--
-- TOC entry 5246 (class 0 OID 0)
-- Dependencies: 748
-- Name: logistique_vehicule_vehicule_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.logistique_vehicule_vehicule_id_seq', 7, true);


--
-- TOC entry 5247 (class 0 OID 0)
-- Dependencies: 751
-- Name: mission_equipements_transportes_mission_equipement_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.mission_equipements_transportes_mission_equipement_id_seq', 7, true);


--
-- TOC entry 5248 (class 0 OID 0)
-- Dependencies: 753
-- Name: mission_logistique_mission_logistique_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.mission_logistique_mission_logistique_id_seq', 9, true);


--
-- TOC entry 5249 (class 0 OID 0)
-- Dependencies: 755
-- Name: mouvement_stock_mouvement_stock_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.mouvement_stock_mouvement_stock_id_seq', 61, true);


--
-- TOC entry 5250 (class 0 OID 0)
-- Dependencies: 757
-- Name: photo_acceptation_photo_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.photo_acceptation_photo_id_seq', 592, true);


--
-- TOC entry 5251 (class 0 OID 0)
-- Dependencies: 759
-- Name: photo_catalogue_photo_type_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.photo_catalogue_photo_type_id_seq', 387, true);


--
-- TOC entry 5252 (class 0 OID 0)
-- Dependencies: 761
-- Name: project_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.project_id_seq', 3, true);


--
-- TOC entry 5253 (class 0 OID 0)
-- Dependencies: 763
-- Name: province_province_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.province_province_id_seq', 16, true);


--
-- TOC entry 5254 (class 0 OID 0)
-- Dependencies: 767
-- Name: signature_acceptation_signature_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.signature_acceptation_signature_id_seq', 18, true);


--
-- TOC entry 5255 (class 0 OID 0)
-- Dependencies: 769
-- Name: signature_catalogue_signature_type_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.signature_catalogue_signature_type_id_seq', 7, true);


--
-- TOC entry 5256 (class 0 OID 0)
-- Dependencies: 772
-- Name: site_reference_site_reference_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.site_reference_site_reference_id_seq', 371, true);


--
-- TOC entry 5257 (class 0 OID 0)
-- Dependencies: 773
-- Name: site_site_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.site_site_id_seq', 371, true);


--
-- TOC entry 5258 (class 0 OID 0)
-- Dependencies: 775
-- Name: site_status_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.site_status_id_seq', 8, true);


--
-- TOC entry 5259 (class 0 OID 0)
-- Dependencies: 777
-- Name: site_type_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.site_type_id_seq', 1, true);


--
-- TOC entry 5260 (class 0 OID 0)
-- Dependencies: 779
-- Name: sites_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.sites_id_seq', 411, true);


--
-- TOC entry 5261 (class 0 OID 0)
-- Dependencies: 781
-- Name: source_energie_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.source_energie_id_seq', 4, true);


--
-- TOC entry 5262 (class 0 OID 0)
-- Dependencies: 783
-- Name: statut_commande_statut_commande_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.statut_commande_statut_commande_id_seq', 5, true);


--
-- TOC entry 5263 (class 0 OID 0)
-- Dependencies: 785
-- Name: statut_equipement_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.statut_equipement_id_seq', 7, true);


--
-- TOC entry 5264 (class 0 OID 0)
-- Dependencies: 787
-- Name: statut_projet_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.statut_projet_id_seq', 6, true);


--
-- TOC entry 5265 (class 0 OID 0)
-- Dependencies: 789
-- Name: stock_stock_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.stock_stock_id_seq', 10, true);


--
-- TOC entry 5266 (class 0 OID 0)
-- Dependencies: 791
-- Name: synchronisation_odk_synchronisation_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.synchronisation_odk_synchronisation_id_seq', 1, false);


--
-- TOC entry 5267 (class 0 OID 0)
-- Dependencies: 793
-- Name: type_bailleur_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.type_bailleur_id_seq', 10, true);


--
-- TOC entry 5268 (class 0 OID 0)
-- Dependencies: 795
-- Name: type_equipement_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.type_equipement_id_seq', 9, true);


--
-- TOC entry 5269 (class 0 OID 0)
-- Dependencies: 797
-- Name: type_mouvement_id_seq; Type: SEQUENCE SET; Schema: nyakiriza; Owner: postapp
--

SELECT pg_catalog.setval('nyakiriza.type_mouvement_id_seq', 2, true);


--
-- TOC entry 4895 (class 2606 OID 72095)
-- Name: affectations_agents affectations_agents_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.affectations_agents
    ADD CONSTRAINT affectations_agents_pkey PRIMARY KEY (id);


--
-- TOC entry 4875 (class 2606 OID 72047)
-- Name: agents agents__uuid_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.agents
    ADD CONSTRAINT agents__uuid_key UNIQUE (_uuid);


--
-- TOC entry 4886 (class 2606 OID 72066)
-- Name: agents_competences agents_competences_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.agents_competences
    ADD CONSTRAINT agents_competences_pkey PRIMARY KEY (id);


--
-- TOC entry 4877 (class 2606 OID 72043)
-- Name: agents agents_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.agents
    ADD CONSTRAINT agents_pkey PRIMARY KEY (id);


--
-- TOC entry 4879 (class 2606 OID 72045)
-- Name: agents agents_telephone_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.agents
    ADD CONSTRAINT agents_telephone_key UNIQUE (telephone);


--
-- TOC entry 4689 (class 2606 OID 69537)
-- Name: bailleur bailleur_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.bailleur
    ADD CONSTRAINT bailleur_pkey PRIMARY KEY (id);


--
-- TOC entry 4691 (class 2606 OID 69539)
-- Name: commande commande_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.commande
    ADD CONSTRAINT commande_pkey PRIMARY KEY (commande_id);


--
-- TOC entry 4693 (class 2606 OID 69541)
-- Name: commande commande_reference_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.commande
    ADD CONSTRAINT commande_reference_key UNIQUE (reference);


--
-- TOC entry 4695 (class 2606 OID 69543)
-- Name: commune commune_code_odk_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.commune
    ADD CONSTRAINT commune_code_odk_key UNIQUE (code_odk);


--
-- TOC entry 4697 (class 2606 OID 69545)
-- Name: commune commune_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.commune
    ADD CONSTRAINT commune_pkey PRIMARY KEY (commune_id);


--
-- TOC entry 4882 (class 2606 OID 72060)
-- Name: competences competences_nom_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.competences
    ADD CONSTRAINT competences_nom_key UNIQUE (nom);


--
-- TOC entry 4884 (class 2606 OID 72058)
-- Name: competences competences_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.competences
    ADD CONSTRAINT competences_pkey PRIMARY KEY (id);


--
-- TOC entry 4702 (class 2606 OID 69547)
-- Name: controle_catalogue controle_catalogue_code_odk_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.controle_catalogue
    ADD CONSTRAINT controle_catalogue_code_odk_key UNIQUE (code_odk);


--
-- TOC entry 4704 (class 2606 OID 69549)
-- Name: controle_catalogue controle_catalogue_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.controle_catalogue
    ADD CONSTRAINT controle_catalogue_pkey PRIMARY KEY (controle_id);


--
-- TOC entry 4708 (class 2606 OID 69551)
-- Name: controle_reponse controle_reponse_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.controle_reponse
    ADD CONSTRAINT controle_reponse_pkey PRIMARY KEY (reponse_id);


--
-- TOC entry 4713 (class 2606 OID 69553)
-- Name: devises devises_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.devises
    ADD CONSTRAINT devises_pkey PRIMARY KEY (id);


--
-- TOC entry 4715 (class 2606 OID 69555)
-- Name: district district_code_odk_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.district
    ADD CONSTRAINT district_code_odk_key UNIQUE (code_odk);


--
-- TOC entry 4717 (class 2606 OID 69557)
-- Name: district district_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.district
    ADD CONSTRAINT district_pkey PRIMARY KEY (district_id);


--
-- TOC entry 4907 (class 2606 OID 72536)
-- Name: district_sanitaire district_sanitaire_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.district_sanitaire
    ADD CONSTRAINT district_sanitaire_pkey PRIMARY KEY (id);


--
-- TOC entry 4902 (class 2606 OID 72117)
-- Name: enrolements_agents enrolements_agents__uuid_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.enrolements_agents
    ADD CONSTRAINT enrolements_agents__uuid_key UNIQUE (_uuid);


--
-- TOC entry 4904 (class 2606 OID 72115)
-- Name: enrolements_agents enrolements_agents_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.enrolements_agents
    ADD CONSTRAINT enrolements_agents_pkey PRIMARY KEY (id);


--
-- TOC entry 4722 (class 2606 OID 69559)
-- Name: entrepots entrepots_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.entrepots
    ADD CONSTRAINT entrepots_pkey PRIMARY KEY (entrepot_id);


--
-- TOC entry 4724 (class 2606 OID 69561)
-- Name: equipements equipements_device_id_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.equipements
    ADD CONSTRAINT equipements_device_id_key UNIQUE (device_id);


--
-- TOC entry 4726 (class 2606 OID 69563)
-- Name: equipements equipements_ligne_service_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.equipements
    ADD CONSTRAINT equipements_ligne_service_key UNIQUE (ligne_service);


--
-- TOC entry 4728 (class 2606 OID 69565)
-- Name: equipements equipements_numero_kit_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.equipements
    ADD CONSTRAINT equipements_numero_kit_key UNIQUE (numero_kit);


--
-- TOC entry 4730 (class 2606 OID 69567)
-- Name: equipements equipements_numero_serie_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.equipements
    ADD CONSTRAINT equipements_numero_serie_key UNIQUE (numero_serie);


--
-- TOC entry 4732 (class 2606 OID 69569)
-- Name: equipements equipements_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.equipements
    ADD CONSTRAINT equipements_pkey PRIMARY KEY (id);


--
-- TOC entry 4891 (class 2606 OID 72088)
-- Name: equipes equipes_nom_equipe_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.equipes
    ADD CONSTRAINT equipes_nom_equipe_key UNIQUE (nom_equipe);


--
-- TOC entry 4893 (class 2606 OID 72086)
-- Name: equipes equipes_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.equipes
    ADD CONSTRAINT equipes_pkey PRIMARY KEY (id);


--
-- TOC entry 4734 (class 2606 OID 69571)
-- Name: fiche_acceptation fiche_acceptation_id_collecte_odk_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.fiche_acceptation
    ADD CONSTRAINT fiche_acceptation_id_collecte_odk_key UNIQUE (id_collecte_odk);


--
-- TOC entry 4736 (class 2606 OID 69573)
-- Name: fiche_acceptation fiche_acceptation_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.fiche_acceptation
    ADD CONSTRAINT fiche_acceptation_pkey PRIMARY KEY (fiche_id);


--
-- TOC entry 4741 (class 2606 OID 69575)
-- Name: fiche_installateur fiche_installateur_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.fiche_installateur
    ADD CONSTRAINT fiche_installateur_pkey PRIMARY KEY (fiche_installateur_id);


--
-- TOC entry 4871 (class 2606 OID 72032)
-- Name: fonctions fonctions_nom_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.fonctions
    ADD CONSTRAINT fonctions_nom_key UNIQUE (nom);


--
-- TOC entry 4873 (class 2606 OID 72030)
-- Name: fonctions fonctions_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.fonctions
    ADD CONSTRAINT fonctions_pkey PRIMARY KEY (id);


--
-- TOC entry 4746 (class 2606 OID 69577)
-- Name: fournisseur fournisseur_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.fournisseur
    ADD CONSTRAINT fournisseur_pkey PRIMARY KEY (id);


--
-- TOC entry 4748 (class 2606 OID 69579)
-- Name: installateur installateur_code_odk_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.installateur
    ADD CONSTRAINT installateur_code_odk_key UNIQUE (code_odk);


--
-- TOC entry 4750 (class 2606 OID 69581)
-- Name: installateur installateur_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.installateur
    ADD CONSTRAINT installateur_pkey PRIMARY KEY (installateur_id);


--
-- TOC entry 4763 (class 2606 OID 69583)
-- Name: installation_kit_starlink_json installation_kit_starlink_json_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.installation_kit_starlink_json
    ADD CONSTRAINT installation_kit_starlink_json_pkey PRIMARY KEY (id_json);


--
-- TOC entry 4752 (class 2606 OID 69585)
-- Name: installation installation_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.installation
    ADD CONSTRAINT installation_pkey PRIMARY KEY (installation_id);


--
-- TOC entry 4766 (class 2606 OID 69587)
-- Name: journal_audit journal_audit_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.journal_audit
    ADD CONSTRAINT journal_audit_pkey PRIMARY KEY (audit_id);


--
-- TOC entry 4768 (class 2606 OID 69589)
-- Name: logistique_chauffeur logistique_chauffeur_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.logistique_chauffeur
    ADD CONSTRAINT logistique_chauffeur_pkey PRIMARY KEY (chauffeur_id);


--
-- TOC entry 4770 (class 2606 OID 69591)
-- Name: logistique_vehicule logistique_vehicule_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.logistique_vehicule
    ADD CONSTRAINT logistique_vehicule_pkey PRIMARY KEY (vehicule_id);


--
-- TOC entry 4772 (class 2606 OID 69593)
-- Name: logistique_vehicule logistique_vehicule_plaque_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.logistique_vehicule
    ADD CONSTRAINT logistique_vehicule_plaque_key UNIQUE (plaque);


--
-- TOC entry 4774 (class 2606 OID 69595)
-- Name: mesure_fonctionnement mesure_fonctionnement_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.mesure_fonctionnement
    ADD CONSTRAINT mesure_fonctionnement_pkey PRIMARY KEY (fiche_id);


--
-- TOC entry 4776 (class 2606 OID 69597)
-- Name: mission_equipements_transportes mission_equipements_transportes_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.mission_equipements_transportes
    ADD CONSTRAINT mission_equipements_transportes_pkey PRIMARY KEY (mission_equipement_id);


--
-- TOC entry 4778 (class 2606 OID 69599)
-- Name: mission_logistique mission_logistique_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.mission_logistique
    ADD CONSTRAINT mission_logistique_pkey PRIMARY KEY (mission_logistique_id);


--
-- TOC entry 4780 (class 2606 OID 69601)
-- Name: mouvement_stock mouvement_stock_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.mouvement_stock
    ADD CONSTRAINT mouvement_stock_pkey PRIMARY KEY (mouvement_stock_id);


--
-- TOC entry 4783 (class 2606 OID 69603)
-- Name: photo_acceptation photo_acceptation_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.photo_acceptation
    ADD CONSTRAINT photo_acceptation_pkey PRIMARY KEY (photo_id);


--
-- TOC entry 4787 (class 2606 OID 69605)
-- Name: photo_catalogue photo_catalogue_code_odk_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.photo_catalogue
    ADD CONSTRAINT photo_catalogue_code_odk_key UNIQUE (code_odk);


--
-- TOC entry 4789 (class 2606 OID 69607)
-- Name: photo_catalogue photo_catalogue_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.photo_catalogue
    ADD CONSTRAINT photo_catalogue_pkey PRIMARY KEY (photo_type_id);


--
-- TOC entry 4793 (class 2606 OID 69609)
-- Name: project project_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.project
    ADD CONSTRAINT project_pkey PRIMARY KEY (id);


--
-- TOC entry 4795 (class 2606 OID 69611)
-- Name: province province_code_odk_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.province
    ADD CONSTRAINT province_code_odk_key UNIQUE (code_odk);


--
-- TOC entry 4797 (class 2606 OID 69613)
-- Name: province province_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.province
    ADD CONSTRAINT province_pkey PRIMARY KEY (province_id);


--
-- TOC entry 4801 (class 2606 OID 69615)
-- Name: ref_conformite ref_conformite_libelle_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.ref_conformite
    ADD CONSTRAINT ref_conformite_libelle_key UNIQUE (libelle);


--
-- TOC entry 4803 (class 2606 OID 69617)
-- Name: ref_conformite ref_conformite_ordre_affichage_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.ref_conformite
    ADD CONSTRAINT ref_conformite_ordre_affichage_key UNIQUE (ordre_affichage);


--
-- TOC entry 4805 (class 2606 OID 69619)
-- Name: ref_conformite ref_conformite_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.ref_conformite
    ADD CONSTRAINT ref_conformite_pkey PRIMARY KEY (code);


--
-- TOC entry 4807 (class 2606 OID 69621)
-- Name: ref_decision_acceptation ref_decision_acceptation_libelle_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.ref_decision_acceptation
    ADD CONSTRAINT ref_decision_acceptation_libelle_key UNIQUE (libelle);


--
-- TOC entry 4809 (class 2606 OID 69623)
-- Name: ref_decision_acceptation ref_decision_acceptation_ordre_affichage_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.ref_decision_acceptation
    ADD CONSTRAINT ref_decision_acceptation_ordre_affichage_key UNIQUE (ordre_affichage);


--
-- TOC entry 4811 (class 2606 OID 69625)
-- Name: ref_decision_acceptation ref_decision_acceptation_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.ref_decision_acceptation
    ADD CONSTRAINT ref_decision_acceptation_pkey PRIMARY KEY (code);


--
-- TOC entry 4813 (class 2606 OID 69627)
-- Name: signature_acceptation signature_acceptation_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.signature_acceptation
    ADD CONSTRAINT signature_acceptation_pkey PRIMARY KEY (signature_id);


--
-- TOC entry 4817 (class 2606 OID 69629)
-- Name: signature_catalogue signature_catalogue_code_odk_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.signature_catalogue
    ADD CONSTRAINT signature_catalogue_code_odk_key UNIQUE (code_odk);


--
-- TOC entry 4819 (class 2606 OID 69631)
-- Name: signature_catalogue signature_catalogue_ordre_affichage_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.signature_catalogue
    ADD CONSTRAINT signature_catalogue_ordre_affichage_key UNIQUE (ordre_affichage);


--
-- TOC entry 4821 (class 2606 OID 69633)
-- Name: signature_catalogue signature_catalogue_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.signature_catalogue
    ADD CONSTRAINT signature_catalogue_pkey PRIMARY KEY (signature_type_id);


--
-- TOC entry 4824 (class 2606 OID 69635)
-- Name: site site_code_odk_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.site
    ADD CONSTRAINT site_code_odk_key UNIQUE (code_odk);


--
-- TOC entry 4826 (class 2606 OID 69637)
-- Name: site site_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.site
    ADD CONSTRAINT site_pkey PRIMARY KEY (site_id);


--
-- TOC entry 4831 (class 2606 OID 69639)
-- Name: site_reference site_reference_code_odk_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.site_reference
    ADD CONSTRAINT site_reference_code_odk_key UNIQUE (code_odk);


--
-- TOC entry 4833 (class 2606 OID 69641)
-- Name: site_reference site_reference_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.site_reference
    ADD CONSTRAINT site_reference_pkey PRIMARY KEY (site_reference_id);


--
-- TOC entry 4837 (class 2606 OID 69643)
-- Name: site_status site_status_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.site_status
    ADD CONSTRAINT site_status_pkey PRIMARY KEY (id);


--
-- TOC entry 4839 (class 2606 OID 69645)
-- Name: site_type site_type_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.site_type
    ADD CONSTRAINT site_type_pkey PRIMARY KEY (id);


--
-- TOC entry 4841 (class 2606 OID 69647)
-- Name: sites sites_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.sites
    ADD CONSTRAINT sites_pkey PRIMARY KEY (id);


--
-- TOC entry 4843 (class 2606 OID 69649)
-- Name: source_energie source_energie_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.source_energie
    ADD CONSTRAINT source_energie_pkey PRIMARY KEY (id);


--
-- TOC entry 4845 (class 2606 OID 69651)
-- Name: statut_commande statut_commande_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.statut_commande
    ADD CONSTRAINT statut_commande_pkey PRIMARY KEY (statut_commande_id);


--
-- TOC entry 4847 (class 2606 OID 69653)
-- Name: statut_equipement statut_equipement_libelle_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.statut_equipement
    ADD CONSTRAINT statut_equipement_libelle_key UNIQUE (libelle);


--
-- TOC entry 4849 (class 2606 OID 69655)
-- Name: statut_equipement statut_equipement_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.statut_equipement
    ADD CONSTRAINT statut_equipement_pkey PRIMARY KEY (id);


--
-- TOC entry 4851 (class 2606 OID 69657)
-- Name: statut_projet statut_projet_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.statut_projet
    ADD CONSTRAINT statut_projet_pkey PRIMARY KEY (id);


--
-- TOC entry 4853 (class 2606 OID 69659)
-- Name: stock stock_equipement_id_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.stock
    ADD CONSTRAINT stock_equipement_id_key UNIQUE (type_equipement_id);


--
-- TOC entry 4855 (class 2606 OID 69661)
-- Name: stock stock_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.stock
    ADD CONSTRAINT stock_pkey PRIMARY KEY (stock_id);


--
-- TOC entry 4859 (class 2606 OID 69663)
-- Name: synchronisation_odk synchronisation_odk_instance_id_odk_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.synchronisation_odk
    ADD CONSTRAINT synchronisation_odk_instance_id_odk_key UNIQUE (instance_id_odk);


--
-- TOC entry 4861 (class 2606 OID 69665)
-- Name: synchronisation_odk synchronisation_odk_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.synchronisation_odk
    ADD CONSTRAINT synchronisation_odk_pkey PRIMARY KEY (synchronisation_id);


--
-- TOC entry 4863 (class 2606 OID 69667)
-- Name: type_bailleur type_bailleur_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.type_bailleur
    ADD CONSTRAINT type_bailleur_pkey PRIMARY KEY (id);


--
-- TOC entry 4865 (class 2606 OID 69669)
-- Name: type_equipement type_equipement_code_key; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.type_equipement
    ADD CONSTRAINT type_equipement_code_key UNIQUE (code);


--
-- TOC entry 4867 (class 2606 OID 69671)
-- Name: type_equipement type_equipement_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.type_equipement
    ADD CONSTRAINT type_equipement_pkey PRIMARY KEY (id);


--
-- TOC entry 4869 (class 2606 OID 69673)
-- Name: type_mouvement type_mouvement_pkey; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.type_mouvement
    ADD CONSTRAINT type_mouvement_pkey PRIMARY KEY (id);


--
-- TOC entry 4889 (class 2606 OID 72068)
-- Name: agents_competences uq_agent_competence; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.agents_competences
    ADD CONSTRAINT uq_agent_competence UNIQUE (agent_id, competence_id);


--
-- TOC entry 4900 (class 2606 OID 72097)
-- Name: affectations_agents uq_agent_equipe; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.affectations_agents
    ADD CONSTRAINT uq_agent_equipe UNIQUE (agent_id, equipe_id);


--
-- TOC entry 4700 (class 2606 OID 69675)
-- Name: commune uq_commune_district_nom; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.commune
    ADD CONSTRAINT uq_commune_district_nom UNIQUE (district_id, nom);


--
-- TOC entry 4706 (class 2606 OID 69677)
-- Name: controle_catalogue uq_controle_ordre; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.controle_catalogue
    ADD CONSTRAINT uq_controle_ordre UNIQUE (ordre_affichage);


--
-- TOC entry 4711 (class 2606 OID 69679)
-- Name: controle_reponse uq_controle_reponse; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.controle_reponse
    ADD CONSTRAINT uq_controle_reponse UNIQUE (fiche_id, controle_id);


--
-- TOC entry 4720 (class 2606 OID 69681)
-- Name: district uq_district_province_nom; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.district
    ADD CONSTRAINT uq_district_province_nom UNIQUE (province_id, nom);


--
-- TOC entry 4743 (class 2606 OID 69683)
-- Name: fiche_installateur uq_fiche_installateur; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.fiche_installateur
    ADD CONSTRAINT uq_fiche_installateur UNIQUE (fiche_id, installateur_id);


--
-- TOC entry 4755 (class 2606 OID 69685)
-- Name: installation uq_installation_antenne; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.installation
    ADD CONSTRAINT uq_installation_antenne UNIQUE (numero_serie_antenne);


--
-- TOC entry 4757 (class 2606 OID 69687)
-- Name: installation uq_installation_numero_kit; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.installation
    ADD CONSTRAINT uq_installation_numero_kit UNIQUE (numero_kit);


--
-- TOC entry 4759 (class 2606 OID 69689)
-- Name: installation uq_installation_qos; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.installation
    ADD CONSTRAINT uq_installation_qos UNIQUE (numero_serie_qos);


--
-- TOC entry 4761 (class 2606 OID 69691)
-- Name: installation uq_installation_routeur; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.installation
    ADD CONSTRAINT uq_installation_routeur UNIQUE (numero_serie_routeur);


--
-- TOC entry 4785 (class 2606 OID 69693)
-- Name: photo_acceptation uq_photo_fiche_type; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.photo_acceptation
    ADD CONSTRAINT uq_photo_fiche_type UNIQUE (fiche_id, photo_type_id);


--
-- TOC entry 4791 (class 2606 OID 69695)
-- Name: photo_catalogue uq_photo_ordre; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.photo_catalogue
    ADD CONSTRAINT uq_photo_ordre UNIQUE (ordre_affichage);


--
-- TOC entry 4799 (class 2606 OID 69697)
-- Name: province uq_province_nom; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.province
    ADD CONSTRAINT uq_province_nom UNIQUE (nom);


--
-- TOC entry 4815 (class 2606 OID 69699)
-- Name: signature_acceptation uq_signature_fiche_type; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.signature_acceptation
    ADD CONSTRAINT uq_signature_fiche_type UNIQUE (fiche_id, signature_type_id);


--
-- TOC entry 4828 (class 2606 OID 69701)
-- Name: site uq_site_commune_nom; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.site
    ADD CONSTRAINT uq_site_commune_nom UNIQUE (commune_id, nom);


--
-- TOC entry 4835 (class 2606 OID 69703)
-- Name: site_reference uq_site_reference; Type: CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.site_reference
    ADD CONSTRAINT uq_site_reference UNIQUE (site_id, nom_reference);


--
-- TOC entry 4896 (class 1259 OID 72120)
-- Name: idx_affectations_agent; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX idx_affectations_agent ON nyakiriza.affectations_agents USING btree (agent_id);


--
-- TOC entry 4897 (class 1259 OID 72121)
-- Name: idx_affectations_equipe; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX idx_affectations_equipe ON nyakiriza.affectations_agents USING btree (equipe_id);


--
-- TOC entry 4887 (class 1259 OID 72119)
-- Name: idx_agents_competences_agent; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX idx_agents_competences_agent ON nyakiriza.agents_competences USING btree (agent_id);


--
-- TOC entry 4880 (class 1259 OID 72118)
-- Name: idx_agents_nom_prenom; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX idx_agents_nom_prenom ON nyakiriza.agents USING btree (nom, prenom);


--
-- TOC entry 4905 (class 1259 OID 72122)
-- Name: idx_enrolements_telephone; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX idx_enrolements_telephone ON nyakiriza.enrolements_agents USING btree (telephone_saisi);


--
-- TOC entry 4764 (class 1259 OID 69704)
-- Name: ix_audit_fiche_date; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX ix_audit_fiche_date ON nyakiriza.journal_audit USING btree (fiche_id, effectue_at DESC);


--
-- TOC entry 4698 (class 1259 OID 69705)
-- Name: ix_commune_district; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX ix_commune_district ON nyakiriza.commune USING btree (district_id);


--
-- TOC entry 4709 (class 1259 OID 69706)
-- Name: ix_controle_resultat; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX ix_controle_resultat ON nyakiriza.controle_reponse USING btree (resultat);


--
-- TOC entry 4718 (class 1259 OID 69707)
-- Name: ix_district_province; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX ix_district_province ON nyakiriza.district USING btree (province_id);


--
-- TOC entry 4737 (class 1259 OID 69708)
-- Name: ix_fiche_date; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX ix_fiche_date ON nyakiriza.fiche_acceptation USING btree (date_collecte DESC);


--
-- TOC entry 4738 (class 1259 OID 69709)
-- Name: ix_fiche_installation; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX ix_fiche_installation ON nyakiriza.fiche_acceptation USING btree (installation_id);


--
-- TOC entry 4739 (class 1259 OID 69710)
-- Name: ix_fiche_statut; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX ix_fiche_statut ON nyakiriza.fiche_acceptation USING btree (statut);


--
-- TOC entry 4753 (class 1259 OID 69711)
-- Name: ix_installation_reference; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX ix_installation_reference ON nyakiriza.installation USING btree (site_reference_id);


--
-- TOC entry 4781 (class 1259 OID 69712)
-- Name: ix_photo_fiche; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX ix_photo_fiche ON nyakiriza.photo_acceptation USING btree (fiche_id);


--
-- TOC entry 4829 (class 1259 OID 69713)
-- Name: ix_reference_site; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX ix_reference_site ON nyakiriza.site_reference USING btree (site_id);


--
-- TOC entry 4822 (class 1259 OID 69714)
-- Name: ix_site_commune; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX ix_site_commune ON nyakiriza.site USING btree (commune_id);


--
-- TOC entry 4856 (class 1259 OID 69715)
-- Name: ix_sync_donnees_gin; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX ix_sync_donnees_gin ON nyakiriza.synchronisation_odk USING gin (donnees_brutes);


--
-- TOC entry 4857 (class 1259 OID 69716)
-- Name: ix_sync_fiche; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE INDEX ix_sync_fiche ON nyakiriza.synchronisation_odk USING btree (fiche_id);


--
-- TOC entry 4898 (class 1259 OID 72108)
-- Name: uq_affectation_responsable_par_equipe; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE UNIQUE INDEX uq_affectation_responsable_par_equipe ON nyakiriza.affectations_agents USING btree (equipe_id) WHERE (est_resp = true);


--
-- TOC entry 4744 (class 1259 OID 69717)
-- Name: uq_fiche_installateur_principal; Type: INDEX; Schema: nyakiriza; Owner: postapp
--

CREATE UNIQUE INDEX uq_fiche_installateur_principal ON nyakiriza.fiche_installateur USING btree (fiche_id) WHERE est_principal;


--
-- TOC entry 5092 (class 2618 OID 69517)
-- Name: v_fiche_resume _RETURN; Type: RULE; Schema: nyakiriza; Owner: postapp
--

CREATE OR REPLACE VIEW nyakiriza.v_fiche_resume AS
 SELECT f.fiche_id,
    f.id_collecte_odk,
    f.date_collecte,
    p.nom AS province,
    d.nom AS district,
    c.nom AS commune,
    s.nom AS site,
    sr.nom_reference,
    i.numero_kit,
    f.statut,
    f.decision_acceptation,
    count(DISTINCT cr.controle_id) FILTER (WHERE ((cr.resultat)::text = 'nc'::text)) AS nombre_non_conformites,
    count(DISTINCT pa.photo_id) AS nombre_photos_collectees
   FROM ((((((((nyakiriza.fiche_acceptation f
     JOIN nyakiriza.installation i ON ((i.installation_id = f.installation_id)))
     JOIN nyakiriza.site_reference sr ON ((sr.site_reference_id = i.site_reference_id)))
     JOIN nyakiriza.site s ON ((s.site_id = sr.site_id)))
     JOIN nyakiriza.commune c ON ((c.commune_id = s.commune_id)))
     JOIN nyakiriza.district d ON ((d.district_id = c.district_id)))
     JOIN nyakiriza.province p ON ((p.province_id = d.province_id)))
     LEFT JOIN nyakiriza.controle_reponse cr ON ((cr.fiche_id = f.fiche_id)))
     LEFT JOIN nyakiriza.photo_acceptation pa ON ((pa.fiche_id = f.fiche_id)))
  GROUP BY f.fiche_id, p.nom, d.nom, c.nom, s.nom, sr.nom_reference, i.numero_kit;


--
-- TOC entry 4934 (class 2620 OID 69719)
-- Name: commune trg_commune_updated; Type: TRIGGER; Schema: nyakiriza; Owner: postapp
--

CREATE TRIGGER trg_commune_updated BEFORE UPDATE ON nyakiriza.commune FOR EACH ROW EXECUTE FUNCTION nyakiriza.set_updated_at();


--
-- TOC entry 4935 (class 2620 OID 69720)
-- Name: controle_reponse trg_controle_updated; Type: TRIGGER; Schema: nyakiriza; Owner: postapp
--

CREATE TRIGGER trg_controle_updated BEFORE UPDATE ON nyakiriza.controle_reponse FOR EACH ROW EXECUTE FUNCTION nyakiriza.set_updated_at();


--
-- TOC entry 4936 (class 2620 OID 69721)
-- Name: district trg_district_updated; Type: TRIGGER; Schema: nyakiriza; Owner: postapp
--

CREATE TRIGGER trg_district_updated BEFORE UPDATE ON nyakiriza.district FOR EACH ROW EXECUTE FUNCTION nyakiriza.set_updated_at();


--
-- TOC entry 4937 (class 2620 OID 69722)
-- Name: fiche_acceptation trg_fiche_updated; Type: TRIGGER; Schema: nyakiriza; Owner: postapp
--

CREATE TRIGGER trg_fiche_updated BEFORE UPDATE ON nyakiriza.fiche_acceptation FOR EACH ROW EXECUTE FUNCTION nyakiriza.set_updated_at();


--
-- TOC entry 4938 (class 2620 OID 69723)
-- Name: installateur trg_installateur_updated; Type: TRIGGER; Schema: nyakiriza; Owner: postapp
--

CREATE TRIGGER trg_installateur_updated BEFORE UPDATE ON nyakiriza.installateur FOR EACH ROW EXECUTE FUNCTION nyakiriza.set_updated_at();


--
-- TOC entry 4939 (class 2620 OID 69724)
-- Name: installation trg_installation_updated; Type: TRIGGER; Schema: nyakiriza; Owner: postapp
--

CREATE TRIGGER trg_installation_updated BEFORE UPDATE ON nyakiriza.installation FOR EACH ROW EXECUTE FUNCTION nyakiriza.set_updated_at();


--
-- TOC entry 4940 (class 2620 OID 69725)
-- Name: mesure_fonctionnement trg_mesure_updated; Type: TRIGGER; Schema: nyakiriza; Owner: postapp
--

CREATE TRIGGER trg_mesure_updated BEFORE UPDATE ON nyakiriza.mesure_fonctionnement FOR EACH ROW EXECUTE FUNCTION nyakiriza.set_updated_at();


--
-- TOC entry 4941 (class 2620 OID 69726)
-- Name: province trg_province_updated; Type: TRIGGER; Schema: nyakiriza; Owner: postapp
--

CREATE TRIGGER trg_province_updated BEFORE UPDATE ON nyakiriza.province FOR EACH ROW EXECUTE FUNCTION nyakiriza.set_updated_at();


--
-- TOC entry 4943 (class 2620 OID 69727)
-- Name: site_reference trg_reference_updated; Type: TRIGGER; Schema: nyakiriza; Owner: postapp
--

CREATE TRIGGER trg_reference_updated BEFORE UPDATE ON nyakiriza.site_reference FOR EACH ROW EXECUTE FUNCTION nyakiriza.set_updated_at();


--
-- TOC entry 4942 (class 2620 OID 69728)
-- Name: site trg_site_updated; Type: TRIGGER; Schema: nyakiriza; Owner: postapp
--

CREATE TRIGGER trg_site_updated BEFORE UPDATE ON nyakiriza.site FOR EACH ROW EXECUTE FUNCTION nyakiriza.set_updated_at();


--
-- TOC entry 4932 (class 2606 OID 72098)
-- Name: affectations_agents affectations_agents_agent_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.affectations_agents
    ADD CONSTRAINT affectations_agents_agent_id_fkey FOREIGN KEY (agent_id) REFERENCES nyakiriza.agents(id) ON DELETE CASCADE;


--
-- TOC entry 4933 (class 2606 OID 72103)
-- Name: affectations_agents affectations_agents_equipe_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.affectations_agents
    ADD CONSTRAINT affectations_agents_equipe_id_fkey FOREIGN KEY (equipe_id) REFERENCES nyakiriza.equipes(id) ON DELETE CASCADE;


--
-- TOC entry 4930 (class 2606 OID 72069)
-- Name: agents_competences agents_competences_agent_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.agents_competences
    ADD CONSTRAINT agents_competences_agent_id_fkey FOREIGN KEY (agent_id) REFERENCES nyakiriza.agents(id) ON DELETE CASCADE;


--
-- TOC entry 4931 (class 2606 OID 72074)
-- Name: agents_competences agents_competences_competence_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.agents_competences
    ADD CONSTRAINT agents_competences_competence_id_fkey FOREIGN KEY (competence_id) REFERENCES nyakiriza.competences(id) ON DELETE RESTRICT;


--
-- TOC entry 4929 (class 2606 OID 72048)
-- Name: agents agents_fonction_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.agents
    ADD CONSTRAINT agents_fonction_id_fkey FOREIGN KEY (fonction_id) REFERENCES nyakiriza.fonctions(id);


--
-- TOC entry 4908 (class 2606 OID 69729)
-- Name: commande commande_statut_commande_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.commande
    ADD CONSTRAINT commande_statut_commande_id_fkey FOREIGN KEY (statut_commande_id) REFERENCES nyakiriza.statut_commande(statut_commande_id);


--
-- TOC entry 4909 (class 2606 OID 69734)
-- Name: commune commune_district_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.commune
    ADD CONSTRAINT commune_district_id_fkey FOREIGN KEY (district_id) REFERENCES nyakiriza.district(district_id) ON UPDATE CASCADE ON DELETE RESTRICT;


--
-- TOC entry 4910 (class 2606 OID 69739)
-- Name: controle_reponse controle_reponse_controle_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.controle_reponse
    ADD CONSTRAINT controle_reponse_controle_id_fkey FOREIGN KEY (controle_id) REFERENCES nyakiriza.controle_catalogue(controle_id) ON UPDATE CASCADE ON DELETE RESTRICT;


--
-- TOC entry 4911 (class 2606 OID 69744)
-- Name: controle_reponse controle_reponse_fiche_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.controle_reponse
    ADD CONSTRAINT controle_reponse_fiche_id_fkey FOREIGN KEY (fiche_id) REFERENCES nyakiriza.fiche_acceptation(fiche_id) ON UPDATE CASCADE ON DELETE CASCADE;


--
-- TOC entry 4912 (class 2606 OID 69749)
-- Name: controle_reponse controle_reponse_resultat_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.controle_reponse
    ADD CONSTRAINT controle_reponse_resultat_fkey FOREIGN KEY (resultat) REFERENCES nyakiriza.ref_conformite(code) ON UPDATE CASCADE ON DELETE RESTRICT;


--
-- TOC entry 4913 (class 2606 OID 69754)
-- Name: district district_province_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.district
    ADD CONSTRAINT district_province_id_fkey FOREIGN KEY (province_id) REFERENCES nyakiriza.province(province_id) ON UPDATE CASCADE ON DELETE RESTRICT;


--
-- TOC entry 4914 (class 2606 OID 69759)
-- Name: fiche_acceptation fiche_acceptation_decision_acceptation_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.fiche_acceptation
    ADD CONSTRAINT fiche_acceptation_decision_acceptation_fkey FOREIGN KEY (decision_acceptation) REFERENCES nyakiriza.ref_decision_acceptation(code) ON UPDATE CASCADE ON DELETE RESTRICT;


--
-- TOC entry 4915 (class 2606 OID 69764)
-- Name: fiche_acceptation fiche_acceptation_installation_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.fiche_acceptation
    ADD CONSTRAINT fiche_acceptation_installation_id_fkey FOREIGN KEY (installation_id) REFERENCES nyakiriza.installation(installation_id) ON UPDATE CASCADE ON DELETE RESTRICT;


--
-- TOC entry 4916 (class 2606 OID 69769)
-- Name: fiche_installateur fiche_installateur_fiche_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.fiche_installateur
    ADD CONSTRAINT fiche_installateur_fiche_id_fkey FOREIGN KEY (fiche_id) REFERENCES nyakiriza.fiche_acceptation(fiche_id) ON UPDATE CASCADE ON DELETE CASCADE;


--
-- TOC entry 4917 (class 2606 OID 69774)
-- Name: fiche_installateur fiche_installateur_installateur_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.fiche_installateur
    ADD CONSTRAINT fiche_installateur_installateur_id_fkey FOREIGN KEY (installateur_id) REFERENCES nyakiriza.installateur(installateur_id) ON UPDATE CASCADE ON DELETE RESTRICT;


--
-- TOC entry 4918 (class 2606 OID 69779)
-- Name: installation installation_site_reference_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.installation
    ADD CONSTRAINT installation_site_reference_id_fkey FOREIGN KEY (site_reference_id) REFERENCES nyakiriza.site_reference(site_reference_id) ON UPDATE CASCADE ON DELETE RESTRICT;


--
-- TOC entry 4919 (class 2606 OID 69784)
-- Name: journal_audit journal_audit_fiche_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.journal_audit
    ADD CONSTRAINT journal_audit_fiche_id_fkey FOREIGN KEY (fiche_id) REFERENCES nyakiriza.fiche_acceptation(fiche_id) ON UPDATE CASCADE ON DELETE CASCADE;


--
-- TOC entry 4920 (class 2606 OID 69789)
-- Name: mesure_fonctionnement mesure_fonctionnement_fiche_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.mesure_fonctionnement
    ADD CONSTRAINT mesure_fonctionnement_fiche_id_fkey FOREIGN KEY (fiche_id) REFERENCES nyakiriza.fiche_acceptation(fiche_id) ON UPDATE CASCADE ON DELETE CASCADE;


--
-- TOC entry 4921 (class 2606 OID 69794)
-- Name: mouvement_stock mouvement_stock_commande_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.mouvement_stock
    ADD CONSTRAINT mouvement_stock_commande_id_fkey FOREIGN KEY (commande_id) REFERENCES nyakiriza.commande(commande_id);


--
-- TOC entry 4922 (class 2606 OID 69799)
-- Name: photo_acceptation photo_acceptation_fiche_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.photo_acceptation
    ADD CONSTRAINT photo_acceptation_fiche_id_fkey FOREIGN KEY (fiche_id) REFERENCES nyakiriza.fiche_acceptation(fiche_id) ON UPDATE CASCADE ON DELETE CASCADE;


--
-- TOC entry 4923 (class 2606 OID 69804)
-- Name: photo_acceptation photo_acceptation_photo_type_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.photo_acceptation
    ADD CONSTRAINT photo_acceptation_photo_type_id_fkey FOREIGN KEY (photo_type_id) REFERENCES nyakiriza.photo_catalogue(photo_type_id) ON UPDATE CASCADE ON DELETE RESTRICT;


--
-- TOC entry 4924 (class 2606 OID 69809)
-- Name: signature_acceptation signature_acceptation_fiche_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.signature_acceptation
    ADD CONSTRAINT signature_acceptation_fiche_id_fkey FOREIGN KEY (fiche_id) REFERENCES nyakiriza.fiche_acceptation(fiche_id) ON UPDATE CASCADE ON DELETE CASCADE;


--
-- TOC entry 4925 (class 2606 OID 69814)
-- Name: signature_acceptation signature_acceptation_signature_type_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.signature_acceptation
    ADD CONSTRAINT signature_acceptation_signature_type_id_fkey FOREIGN KEY (signature_type_id) REFERENCES nyakiriza.signature_catalogue(signature_type_id) ON UPDATE CASCADE ON DELETE RESTRICT;


--
-- TOC entry 4926 (class 2606 OID 69819)
-- Name: site site_commune_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.site
    ADD CONSTRAINT site_commune_id_fkey FOREIGN KEY (commune_id) REFERENCES nyakiriza.commune(commune_id) ON UPDATE CASCADE ON DELETE RESTRICT;


--
-- TOC entry 4927 (class 2606 OID 69824)
-- Name: site_reference site_reference_site_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.site_reference
    ADD CONSTRAINT site_reference_site_id_fkey FOREIGN KEY (site_id) REFERENCES nyakiriza.site(site_id) ON UPDATE CASCADE ON DELETE RESTRICT;


--
-- TOC entry 4928 (class 2606 OID 69829)
-- Name: synchronisation_odk synchronisation_odk_fiche_id_fkey; Type: FK CONSTRAINT; Schema: nyakiriza; Owner: postapp
--

ALTER TABLE ONLY nyakiriza.synchronisation_odk
    ADD CONSTRAINT synchronisation_odk_fiche_id_fkey FOREIGN KEY (fiche_id) REFERENCES nyakiriza.fiche_acceptation(fiche_id) ON UPDATE CASCADE ON DELETE SET NULL;


-- Completed on 2026-11-09 15:03:11 UTC

--
-- PostgreSQL database dump complete
--

\unrestrict b7bNII0gqQbmOYylBUs363ZwAEvR8A8G900wZArALtWqTyqm4Rd9DYHR3bbLRVi

