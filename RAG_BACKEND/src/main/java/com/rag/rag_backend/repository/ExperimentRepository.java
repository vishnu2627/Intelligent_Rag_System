package com.rag.rag_backend.repository;


import com.rag.rag_backend.entity.Experiment;
import org.springframework.data.jpa.repository.JpaRepository;

public interface ExperimentRepository extends JpaRepository<Experiment, Long> {

}
